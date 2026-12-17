
candles = []
op = []
arr = []
opening = "a"
while True:
    intro = input(""" 
        --- Welcome to the Trading Predictor ---
        --- Please select one of the options ---
        
    1) grow database
    2) vew current percentages
    
    Your anwser: """)
    if intro == "1":
        print("""
    Please whrite each candle opening
        """)
        opening = input(": ")
        var = opening.split()
        arr = [float(num) for num in var]
        numb = len(arr)
        numb2 = numb // 2
        for x in range (0,numb2):
            m = x + 1
            q = m * 2
            z = q - 1
            op.append(arr[z])
        for x in range (0,(len(op) - 1)):
            z = x + 1
            candles.append(op[z] - op[x])   
        for x in range (0,len(candles)):
            if candles[x] >= 0 and candles[x] < 0.4:
                candles[x] = 1
            elif candles[x] >= 0.4 and candles[x] < 0.8:
                candles[x] = 2
            elif candles[x] >= 0.8:
                candles[x] = 3
            elif candles[x] < 0 and candles[x] >= -0.4:
                candles[x] = -1
            elif candles[x] < -0.4 and candles[x] >= -0.8:
                candles[x] = -2
            elif candles[x] < -0.8:
                candles[x] = -3
    elif intro == "2":
        print("""
    The current perentages are:
    """)
        database = {}
        for x in range (0,(len(candles)-3)):
            z = x + 3
            a = x
            b = x + 1
            c = x + 2
            var = 0
            d = str(candles[a])
            e = str(candles[b])
            f = str(candles[c])
            defz = d + e + f
            if defz in database:
                if candles[z] >= 0:
                    database[defz].append(100)
                else:
                    database[defz].append(0)
            else:
                database[defz] = []
                if candles[z] >= 0:
                    database[defz].append(100)
                else:
                    database[defz].append(0)
            xyz = len(database[defz])
        for defz, value in database.items():
            average = sum(value) / len(value)
            rounded = (average * 10 + 0.9999) // 1 / 10
            database[defz] = rounded
            if database[defz] >= 80 or database[defz] <= 20:
                a = len(value)
                b = int(a)
                if b >= 5:
                    print(str(defz) + """   ->   """ + str(database[defz]) + "%")
    else:
        print("invaid entry")