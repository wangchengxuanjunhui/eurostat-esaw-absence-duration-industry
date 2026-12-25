import csv, json
p=r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-Eurostat缺勤时长行业\absence_industry_panel.csv"
rows=list(csv.DictReader(open(p,encoding="utf-8-sig")))
for r in rows:
    if r["is_total"]=="1" and ((r["year"],r["geo"]) in [("2014","LV"),("2024","BG"),("2014","BG"),("2014","CZ"),("2024","CZ"),("2014","DE"),("2024","NO")]):
        print(r["year"],r["geo"],"dge4",r["dge4"],"sum7",r["sum7"],"long4",r["long4"],"share21",r["share21"],"cov",r["cov"],"resid",r["residual_n"],"unspec",r["unspecified_share"])
a=json.load(open(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-Eurostat缺勤时长行业\results_v02_addendum.json",encoding="utf-8"))
rc=a["rest_contrast"]
ks=[k for k in rc["2014"] if k!="_summary" and k in rc["2024"] and rc["2014"][k]["reportable_n_ge10"] and rc["2024"][k]["reportable_n_ge10"]]
xs=[rc["2014"][k]["rest"]["median"] for k in ks]; ys=[rc["2024"][k]["rest"]["median"] for k in ks]
def rank(v):
    s=sorted(range(len(v)), key=lambda i:v[i]); r=[0.0]*len(v); i=0
    while i<len(s):
        j=i
        while j+1<len(s) and v[s[j+1]]==v[s[i]]: j+=1
        avg=(i+j)/2+1
        for k in range(i,j+1): r[s[k]]=avg
        i=j+1
    return r
rx,ry=rank(xs),rank(ys)
n=len(xs); mx=sum(rx)/n; my=sum(ry)/n
rho=sum((u-mx)*(v-my) for u,v in zip(rx,ry))/((sum((u-mx)**2 for u in rx)*sum((v-my)**2 for v in ry))**0.5)
print("n common reportable",n,"spearman rest 2014 vs 2024:",round(rho,4))
