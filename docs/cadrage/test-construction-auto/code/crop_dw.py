import cv2, numpy as np, json
from rtmlib import RTMPose
pose = RTMPose("/home/claude/models/dw-ll_ucoco_384.onnx", model_input_size=(288,384), backend="onnxruntime", device="cpu")
PX=69.77
GT={"nose":(415,660),"eye":(478,582),"ear":(692,560),"shE":(430,885),"shK":(1090,630),"elbow":(520,1330),"wrist":(180,1262)}
img=cv2.imread("/home/claude/cadrage/exemples/02-dbz-goku-ssj-freeza.jpg")
best=None
for box in ([250,0,1255,1920],[0,300,1255,1500],[150,350,1255,1450],[0,0,1255,1920]):
    kp,sc=pose(img,bboxes=[np.array(box,float)]); k=kp[0]
    C=lambda i:k[i]
    e=[np.hypot(*(C(0)-GT["nose"])), min(np.hypot(*(C(1)-GT["eye"])),np.hypot(*(C(2)-GT["eye"]))),
       min(np.hypot(*(C(3)-GT["ear"])),np.hypot(*(C(4)-GT["ear"]))),
       min(np.hypot(*(C(5)-GT["shE"]))+np.hypot(*(C(6)-GT["shK"])), np.hypot(*(C(6)-GT["shE"]))+np.hypot(*(C(5)-GT["shK"])))/2,
       min(np.hypot(*(C(7)-GT["elbow"])),np.hypot(*(C(8)-GT["elbow"]))), min(np.hypot(*(C(9)-GT["wrist"])),np.hypot(*(C(10)-GT["wrist"])))]
    print(box, "erreurs cm:", [round(x/PX,1) for x in e], "moy", round(np.mean(e)/PX,2))
# Itachi : boîte autour de chaque personnage
im2=cv2.imread("/home/claude/cadrage/exemples/03-naruto-itachi-sasuke.jpg")
for name,box in (("sasuke",[0,0,560,580]),("itachi",[560,0,1200,580])):
    kp,sc=pose(im2,bboxes=[np.array(box,float)]); print(name, "nez", kp[0][0].round(), "conf", sc[0][:7].round(2))
