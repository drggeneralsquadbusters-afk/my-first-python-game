import random

def oyun_başlat():
    # Kompýuter 1 bilen 20-niň arasynda tötänleýin bir san saýlaýar
    gizlin_san = random.randint(1, 20)
    synanyşyk_sany = 0
    maksimum_synanyşyk = 5  # Oýunçynyň jemi 5 sany mümkinçiligi bar

    print("🤖 Kompýuter: Men 1 bilen 20 aralygynda bir san saýladym.")
    print(f"Seniň bu sany tapmak üçin {maksimum_synanyşyk} sany mümkinçiligiň bar!\n")

    # Aýlaw (Loop) başlaýar
    while synanyşyk_sany < maksimum_synanyşyk:
        tahmin = int(input("Sany giriziň: "))
        synanyşyk_sany += 1

        # Şertler (Conditionals) arkaly sany barlaýarys
        if tahmin < gizlin_san:
            print("📉 Has uly san giriziň!")
        elif tahmin > gizlin_san:
            print("📈 Has kiçi san giriziň!")
        else:
            print(f"🎉 Gaty gowy! Sen sany {synanyşyk_sany} synanyşykda tapdyň!")
            break
            
        # Galan mümkinçiligi görkezmek
        galan_hukuk = maksimum_synanyşyk - synanyşyk_sany
        if galan_hukuk > 0 and tahmin != gizlin_san:
            print(f"⚠️ Galan mümkinçiligiňiz: {galan_hukuk}\n")

    # Mümkinçilik gutaranda we san tapylmadyk ýagdaýynda
    if tahmin != gizlin_san:
        print(f"\n❌ Oýun gutardy! Mümkinçiligiňiz galdy we utuldyňyz.")
        print(f"🤖 Kompýuteriň saýlan sany: {gizlin_san} lines")

# Oýny işledýäris
oyun_başlat()