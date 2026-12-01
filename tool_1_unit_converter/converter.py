# Pressure = ( pa , kpa , bar , psi , atm )
# Flow Rate = ( l/s , m3/s , l/min , gpm)
# Energy  = (  j , kj , cal , kcal , kwh , btu)

f_to_pa = {
            "pa"  : 1,
            "kpa" : 1000,
            "bar" : 100000,
            "psi" : 6894.757,
            "atm" : 101325,
        }
r_to_l = {
            "l/s"   : 1,
            "m3/s"  : 1000,
            "l/min" : 1/60,
            "gpm"   : 0.0630902    
        }

e_to_j = {   
             "j"    :  1,
             "kj"   :  1000,
             "cal"  :  4.184,
             "kcal" :  4184,
             "kwh"  :  3600000,
             "btu"  :  1055.056,
}

temp_units = ("c" , "f" , "k")

def main():
    print("Pressure = ( pa , kpa , bar , psi , atm )")
    print("Flow Rate = ( l/s , m3/s , l/min , gpm)")
    print("Energy  = (  j , kj , cal , kcal , kwh , btu)")
    print("Temperature = ( c , f , k )")
    
    while True:
        raw = input("Enter value (or 'quit'):").strip().lower()
        if raw == "quit":
            break
        try:
            p = float(raw)
            f = input("From unit:").strip().lower()
            t = input("To unit:").strip().lower()
            result = conversion(p, f, t)
            print(f"{p} {f} = {result:.2f} {t}")
        except ( ValueError , KeyError ):
            print("Invalid number or unit.Try again.")
 

def conversion(p, f, t):
    if f in f_to_pa and t in f_to_pa:
        return p * f_to_pa[f] / f_to_pa[t]
    elif  f in r_to_l and t in r_to_l:
        return p * r_to_l[f] / r_to_l[t]
    elif  f in e_to_j and t in e_to_j:
        return p * e_to_j[f] / e_to_j[t]
    elif f in temp_units and t in temp_units:
        return convert_temp(p , f, t)
    else:
        raise KeyError
    
def convert_temp(p , f, t):
    if f == "c":
        c = p
    elif f == "f":
        c = (p - 32) * 5/9
    elif f == "k":
        c = p - 273.15
    else:
        raise KeyError
    if c < -273.15:
                raise ValueError
    
    if t == "c":
        return c
    elif t == "f":
        return (c * 9/5) + 32
    elif t == "k":
        return c + 273.15
    else:
        raise KeyError

main()



