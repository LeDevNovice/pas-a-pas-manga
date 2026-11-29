# Modèle de coût par pas-à-pas (une case analysée), en USD
img_claude = 1568          # plafond tokens image (standard)
img_openai = 1843          # tokens facturés mesurés (multiplicateur 1.2) gpt-5.4-mini
scen = {"sobre": (3000, 2000), "riche": (6000, 5000)}  # tokens texte entrée, sortie
llm = {  # prix $/M tokens (entrée, sortie), tokens image
 "Claude Haiku 5.5": (0.10, 0.50, img_claude),
 "Claude Sonnet 5.5": (2.00, 10.00, img_claude),
 "GPT-5.4 nano": (0.20, 1.25, 2304),
 "GPT-5.4 mini": (0.75, 4.50, img_openai),
 "Gemini Flash (réf., exclu <18)": (0.75, 3.75, 1300),
}
print("== IA tierce (repères + explications en JSON), coût par case ==")
rows={}
for m,(pi,po,ti) in llm.items():
    r=[]
    for s,(ti_txt,to) in scen.items():
        c=(ti+ti_txt)*pi/1e6 + to*po/1e6
        r.append(c)
    rows[m]=r
    print(f"{m:32s} sobre {r[0]:.5f}  riche {r[1]:.5f}")
print("\n== Génération d'images d'étapes (approche concurrents), 8 images ==")
gen={"Nano Banana (0,039$/img)":0.039,"gpt-image-1-mini medium (0,011$/img)":0.011}
for k,v in gen.items(): print(f"{k:40s} {8*v:.3f}")
print("\n== Serveur à moi, CPU (Cloud Run, facturation à la requête) ==")
vcpu=0.000024; mem=0.0000025; req=0.40/1e6
for secs in (2,5):
    c=2*secs*vcpu + 2*secs*mem + req
    print(f"2 vCPU / 2 GiB pendant {secs}s : {c:.6f} $ ; gratuit jusqu'à ~{180000/(2*secs):.0f} cases/mois (quota vCPU)")
print("\n== Serveur GPU L4 (Cloud Run) ==")
l4=0.0001867
for secs in (5,15):
    c=secs*(l4+4*vcpu+16*mem)
    print(f"VLM ouvert {secs}s : {c:.4f} $/case")
print(f"1 instance L4 allumée 24h/24 : {l4*86400*30:.0f} $/mois (GPU seul)")
print("\n== Coût mensuel par utilisateur ==")
usage={"normal (8 cases/mois)":8,"intensif (30 cases/mois)":30}
opts={"Sur le téléphone":0.0,"Serveur CPU (5s)":2*5*vcpu+2*5*mem+req,
 "Claude Haiku 5.5 (riche)":rows["Claude Haiku 5.5"][1],"GPT-5.4 mini (riche)":rows["GPT-5.4 mini"][1],
 "Claude Sonnet 5.5 (riche)":rows["Claude Sonnet 5.5"][1],"Images générées (Nano Banana x8)":8*0.039}
for o,c in opts.items():
    print(f"{o:34s} " + "  ".join(f"{u}: {n*c:.3f}$" for u,n in usage.items()))
print("\n== Revenu net par abonné ==")
for prix in (2.99,3.99,4.99):
    net=prix/1.20*0.85
    print(f"{prix} €/mois TTC -> HT {prix/1.2:.2f} -> après store 15% : {net:.2f} €")
for an in (24.99,29.99,39.99):
    net=an/1.20*0.85/12
    print(f"{an} €/an TTC -> {net:.2f} €/mois net")
print("\n== Prix implicite par génération chez Sketch Steps ==")
for lab,p,n in [("10 pièces 3,99$",3.99,10),("150 pièces 39,99$",39.99,150),("an 400 générations 49,99$",49.99,400)]:
    print(f"{lab}: {p/n:.3f} $/génération")
