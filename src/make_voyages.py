import random, datetime, json
random.seed(7)
ships = [
 # name, gt, type, length, fuel, routes(list of (from,to,fuel_t,berth_t)), voyages per year
 ("MY Corallina", 499, "Motor yacht", 52, "MGO", [("MTMLA","ITCTA",3,0.6),("ITCTA","ITNAP",4.5,0.8),("ITNAP","FRNCE",8,1.0),("FRNCE","MCMON",0.5,1.2),("MCMON","ESPMI",9.5,1.0),("ESPMI","MTMLA",17,0.8),("MTMLA","HRSPU",14,0.9),("HRSPU","MEKOT",4,0.8),("MEKOT","MTMLA",12,0.6)], 48),
 ("MV Gozo Trader", 2950, "General cargo", 89, "MGO", [("MTMAR","ITCTA",11,0.9),("ITCTA","MTMAR",11,0.8),("MTMAR","TNTUN",13,1.0),("TNTUN","MTMAR",13,0.9),("MTMAR","ITAUG",10,0.8),("ITAUG","MTMAR",10,0.8)], 140),
 ("PSV Sliema Supporter", 1800, "Offshore supply", 70, "MGO", [("MTMLA","LYTIP",22,0.6),("LYTIP","MTMLA",22,0.6),("MTMLA","MTMLA",5,0.4)], 90),
 ("MV Valletta Spirit", 7800, "Container ship", 128, "VLSFO", [("MTMAR","ITGOA",58,3.0),("ITGOA","ESBCN",42,3.2),("ESBCN","MTMAR",61,2.8),("MTMAR","GRPIR",44,2.6),("GRPIR","TRIST",31,3.0),("TRIST","MTMAR",52,2.5)], 66),
]
rows=["Date,Ship,GT,Ship type,Length m,From,To,Fuel type,Fuel t,Berth fuel t"]
start=datetime.date(2026,1,3)
for name,gt,typ,ln,fuel,routes,n in ships:
    step=362/n; first=True
    for i in range(n):
        d=start+datetime.timedelta(days=int(i*step)+random.randint(0,1))
        f,t,ft,bt=routes[i%len(routes)]
        ft=round(ft*random.uniform(.9,1.1),1); bt=round(bt*random.uniform(.85,1.15),1)
        meta=[str(gt),typ,str(ln)] if first else ["","",""]; first=False
        rows.append(",".join([d.isoformat(),name,*meta,f,t,fuel,str(ft),str(bt)]))
csv="\n".join(rows)
open("site/assets/sample-voyages.js","w").write("const SAMPLE_VOYAGES = "+json.dumps(csv)+";\n")
print(len(rows)-1,"voyages")
