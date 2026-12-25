import csv, statistics as st, collections
p=r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat缺勤时长行业\Table_S1_country_year_sector_v0.2.csv"
rows=list(csv.DictReader(open(p,encoding="utf-8-sig")))
print("rows",len(rows), collections.Counter(r["year"] for r in rows))
for yr,sec,exp in [("2024","B",11.18),("2024","I",-7.14),("2014","A",8.21),("2014","I",-7.06)]:
    vals=[float(r["rest_contrast_pp"]) for r in rows if r["year"]==yr and r["nace"]==sec]
    print(yr,sec,len(vals),round(st.median(vals),2),"expected",exp)
