PRODUCTS={"DAP":(0.18,0.46,0.0,1350),"Urea":(0.46,0.0,0.0,266),"MOP":(0.0,0.0,0.60,1700)}  # N,P,K, Rs/50kg bag
def plan(target,soil,acres):
    need=[max(0,t-s) for t,s in zip(target,soil)]  # kg/acre N,P2O5,K2O
    dap=need[1]/PRODUCTS["DAP"][1]; n_from_dap=dap*PRODUCTS["DAP"][0]
    urea=max(0,need[0]-n_from_dap)/PRODUCTS["Urea"][0]
    mop=need[2]/PRODUCTS["MOP"][2]
    return {"DAP":dap,"Urea":urea,"MOP":mop},need
if __name__=="__main__":
    acres=4
    amounts,need=plan(target=(60,30,25),soil=(22,12,18),acres=acres)
    print("Nutrient deficit kg/acre N,P,K:",[round(x,1) for x in need])
    cost=0
    for name,kg in amounts.items():
        bags=kg*acres/50; c=bags*PRODUCTS[name][3]; cost+=c
        print(f"{name:5s} {kg:5.1f} kg/acre -> {kg*acres:6.0f} kg total, {bags:.1f} bags, Rs {c:,.0f}")
    print(f"Total fertiliser cost for {acres} acres: Rs {cost:,.0f}")
