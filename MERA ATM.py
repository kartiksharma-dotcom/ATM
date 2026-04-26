Balance = 70000000.00
pin = "2603"
transactions = {}
transactions_history=[]

def verify():
    SAMBHAVNA=3
    while SAMBHAVNA>0:
        Uin=input("Pin Daal: ")
        if Uin==pin:
            return True
        else:
            print("KRNA KYA CHAHTE HO? ")
            SAMBHAVNA-=1
    print("3 BAAR GLT KR DIYA . CHOR SALLE")
    return False

def balance():
    print("\n"+"="*70)
    print("                    BALANCE")
    print("="*70)
    if verify():
        print("BALANCE: ", Balance)
    else:
        print("\n•PIN TOH SHI DAAL TBHI TOH BALANCE DEKH PAYEGA")
        atm()

def withdraw():
    global Balance
    print("\n"+"="*70)
    print("                    AB NIKAAL PAISE")
    print("="*70)
    if verify():
        print("BALANCE: ", Balance)
        amount=float(input("KITNE NIKALNE H ? "))
        if amount <= 0:
            print("YE GAREEB, KYA CHOR BNEGA RE TU")
        elif amount > Balance:
            print("O GAREEB , AUKAAT MEIN REH")
        else:
            Balance -= amount
            current_withdraw= {
                "Type": "Withdraw",
                "Amount": amount,
                "New Balance": Balance
            }
            transactions_history.append(current_withdraw)
            print("Nikal gaye ", amount, "| Naya Balance:", Balance)

    else:
        print("\n•CHOR SALLE PEHLE PIN SHI DAAL , TBHI TOH PAISE NIKLENGE")
        atm()

def deposit():
    global Balance
    print("\n"+"="*70)
    print("                    Paise Daal")
    print("="*70)
    if verify():
        print("BALANCE: ", Balance)
        amount=float(input("KITNE DAALNE H ? "))
        if amount <= 0:
            print("YE GAREEB, ISKO KYA HI BOLU")
        else:
            Balance += amount
            current_deposit= {
                "Type": "Deposit",
                "Amount": amount,
                "New Balance": Balance
            }
            transactions_history.append(current_deposit)
            print("Daale gaye ", amount, "| Naya Balance:", Balance)

    else:
        print("\n•CHOR SALLE PEHLE PIN SHI DAAL , TBHI TOH PAISE NIKLENGE")
        atm()

def state():
    print("\n"+"="*70)
    print("                    STATEMENT")
    print("="*70)
    if verify():
        print(transactions_history)

    else:
        print("\n•CHOR SALLE PEHLE PIN SHI DAAL , TBHI TOH PAISE NIKLENGE")
        atm()


def atm():
    print("="*50+"\n       WELCOME TO PyATM\n"+ "="*50)
    while True:
        print("\n┌─────────────────────────────┐")
        print("│         MAIN MENU           │")
        print("├─────────────────────────────┤")
        print("│  1. BALANCE CHECK KR        │")
        print("│  2. PAISE NIKAAL            │")
        print("│  3. PAISE DAAL AB           │")
        print("│  4. STATEMENT               │")
        print("│  5. HO GYA KAAM             │")
        print("└─────────────────────────────┘")

        choice = int(input("AB KYA KRNA H? "))
        if 1 <= choice <= 5:
            if   choice == 1: balance()
            elif choice == 2: withdraw()
            elif choice == 3: deposit()
            elif choice == 4: state()
            elif choice == 5:
                print("\n  DHANYAWAD! DIKH MT JAAIYO AB ")
                break
        else:
            print("• KYA CHOR BNEGA RE TU")

atm()
