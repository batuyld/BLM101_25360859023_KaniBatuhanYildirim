hafiza = []
pc = 0
ir = ""
acc=0
komutlar = ["ADD", "SUB", "MUL", "LOAD"]

def komutAl():
    global hafiza,komutlar
    while True:
        print("Komutlari giriniz.")
        komut = input("> ").strip().upper()

        if komut == "HALT":
            print("Komutlar alindi")
            break
        else:
            hafiza.append(komut)

def fetch():
    global pc,ir
    ir = hafiza[pc]
    pc += 1

def decode():
    global ir
    decodeParcalari = ir.split()
    opcode = decodeParcalari[0]
    operand = int(decodeParcalari[1])
    return opcode, operand

def execute(opcode,operand):
    global acc, active, error
    error = False
    if opcode == "LOAD":
        acc = operand
    elif opcode == "ADD":
        acc += operand
    elif opcode == "SUB":
        acc -= operand
    elif opcode == "MUL":
        acc *= operand
    elif opcode == "HALT":
        active = False
    else:
        error = True
        active = False

def calistir():
    global active, hafiza
    active = True
    while active and pc < len(hafiza):
        fetch()
        opcode, operand = decode()
        execute(opcode, operand)
        if error:   
            print("HATA: BİLİNMEYEN OPCODE")
        print(f"PC: {pc} | Akümülator: {acc}")
    print("Program bitti")

while True:
    komutAl()
    calistir()