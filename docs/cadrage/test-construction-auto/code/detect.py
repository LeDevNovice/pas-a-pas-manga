import json, sys, cv2, numpy as np
IMGS = {"goku": "/home/claude/cadrage/exemples/02-dbz-goku-ssj-freeza.jpg",
        "kamehameha": "/home/claude/cadrage/exemples/01-dbz-kamehameha-pere-fils.jpg",
        "itachi": "/home/claude/cadrage/exemples/03-naruto-itachi-sasuke.jpg"}
COCO = ["nose","l_eye","r_eye","l_ear","r_ear","l_shoulder","r_shoulder","l_elbow","r_elbow",
        "l_wrist","r_wrist","l_hip","r_hip","l_knee","r_knee","l_ankle","r_ankle"]
out = {}
# 1) MediaPipe
import mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision
opts = vision.PoseLandmarkerOptions(base_options=mpt.BaseOptions(model_asset_path="/home/claude/models/pose_landmarker_heavy.task"),
        running_mode=vision.RunningMode.IMAGE, num_poses=3, min_pose_detection_confidence=0.2)
det = vision.PoseLandmarker.create_from_options(opts)
MPMAP = {0:"nose",2:"l_eye",5:"r_eye",7:"l_ear",8:"r_ear",11:"l_shoulder",12:"r_shoulder",13:"l_elbow",14:"r_elbow",15:"l_wrist",16:"r_wrist",23:"l_hip",24:"r_hip"}
for k, p in IMGS.items():
    img = cv2.imread(p); H, W = img.shape[:2]
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(rgb)))
    out.setdefault(k, {})["mediapipe"] = [{MPMAP[i]: [lm.x*W, lm.y*H, lm.visibility] for i, lm in enumerate(pose) if i in MPMAP} for pose in r.pose_landmarks]
# 2) DWPose (rtmlib), avec détecteur, puis sans détecteur (boîte = image entière)
from rtmlib import Wholebody, RTMPose, YOLOX
yolo = YOLOX("/home/claude/models/yolox_l.onnx", model_input_size=(640,640), backend="onnxruntime", device="cpu")
pose = RTMPose("/home/claude/models/dw-ll_ucoco_384.onnx", model_input_size=(288,384), backend="onnxruntime", device="cpu")
for k, p in IMGS.items():
    img = cv2.imread(p); H, W = img.shape[:2]
    boxes = yolo(img)
    res = {"boxes": [list(map(float, b)) for b in boxes]}
    for tag, bx in (("dwpose_det", boxes), ("dwpose_full", [np.array([0,0,W,H],dtype=float)])):
        if len(bx) == 0: res[tag] = []; continue
        kps, sc = pose(img, bboxes=bx)
        res[tag] = [{COCO[i]: [float(kp[i][0]), float(kp[i][1]), float(s[i])] for i in range(17)} |
                    {"face68": [[float(a),float(b),float(c)] for (a,b),c in zip(kp[23:91], s[23:91])]} for kp, s in zip(kps, sc)]
    out[k]["dwpose"] = res
# 3) Visages anime (hysts)
from anime_face_detector import create_detector
fd = create_detector("yolov3", device="cpu")
for k, p in IMGS.items():
    preds = fd(cv2.imread(p))
    out[k]["animeface"] = [{"bbox": [float(v) for v in d["bbox"]], "kps": [[float(a) for a in kp] for kp in d["keypoints"]]} for d in preds]
json.dump(out, open("detect/results.json","w"), indent=1)
for k,v in out.items():
    print(k, "MP poses:", len(v["mediapipe"]), "| YOLOX boxes:", len(v["dwpose"]["boxes"]), "| DW det poses:", len(v["dwpose"]["dwpose_det"]), "| anime faces:", len(v["animeface"]))
