hafiza = [] #Alınan komutları tutar
pc = 0 #Program counter, hangi adımda olduğunun bellek adresini tutar.
ir = "" #Instruction Register, yapılacak komutu tutar.
acc=0 #Register, ana veriyi tutar.
komutlar = ["ADD", "SUB", "MUL", "LOAD"] #CPU'da tanımlı komutlar.

def komutAl(): #Kullanıcıdan sırasıyla komutları alır ve belleğe kaydeder.
    global hafiza,komutlar
    while True:
        print("Komutlari giriniz.")
        komut = input("> ").strip().upper()

        if komut == "HALT":
            print("Komutlar alindi")
            break
        else:
            hafiza.append(komut)

def fetch(): #Sayacı arttırır ve sıradaki komutu getirir.
    global pc,ir
    ir = hafiza[pc]
    pc += 1

def decode(): #Komutu çözümler ve opcode ile operandı atar. 
    global ir
    decodeParcalari = ir.split()
    opcode = decodeParcalari[0]
    operand = int(decodeParcalari[1])
    return opcode, operand

def execute(opcode,operand): #Çözülen kodu çalıştırır ve opcode tanımlı değil ise hata verir.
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

def calistir(): #Ana fonksiyondur komutları aldıktan sonra çalıştırılır ve gerekli fonksiyonları sırasıyla çalıştırır.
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