# Basit CPU Komut Döngüsü Simülatörü (Fetch - Decode - Execute)

Bu proje, bir merkezi işlem biriminin (CPU) temel çalışma prensibi olan **Fetch - Decode - Execute (Getir - Çözümle - Çalıştır)** döngüsünü ve **Akümülatör (Accumulator)** tabanlı mimariyi simüle eden komut satırı tabanlı bir Python uygulamasıdır.

---

## 🎯 Kod Ne Yapar?

Program, kullanıcıdan sırasıyla temel makine/assembly benzeri komutları alır, bunları sanal bir bellekte (`hafiza`) depolar ve ardından bir işlemcinin komut işleme adımlarını taklit ederek satır satır yürütür. Her adımda **Program Sayacı (`PC`)** ve **Akümülatör (`ACC`)** değerlerini ekrana yazdırarak işlemcinin iç durumunu adım adım izlemenizi sağlar.

### Desteklenen Komut Seti (Instruction Set)

| Komut (Opcode) | Örnek Kullanım | Açıklama |
| :--- | :--- | :--- |
| **`LOAD`** | `LOAD 10` | Belirtilen sayıyı doğrudan Akümülatör (`acc`) yazmacına yükler. |
| **`ADD`** | `ADD 5` | Belirtilen sayıyı Akümülatördeki mevcut değere ekler. |
| **`SUB`** | `SUB 3` | Belirtilen sayıyı Akümülatördeki mevcut değerden çıkarır. |
| **`MUL`** | `MUL 2` | Akümülatördeki mevcut değeri belirtilen sayı ile çarpar. |
| **`HALT`** | `HALT` | Komut girişini sonlandırır ve belleğe alınan komutların çalıştırılmasını başlatır. |

---

## ⚙️ Nasıl Çalıştırılır?

### Gereksinimler
* Sisteminizde **Python 3.x** kurulu olmalıdır. Harici bir kütüphane gerektirmez.

### Kurulum ve Çalıştırma
1. Depoyu yerel bilgisayarınıza klonlayın veya proje klasörüne gidin:
   ```bash
   git clone https://github.com/batuyld/BLM101_25360859023_KaniBatuhanYildirim
   cd <KLASOR_ADI>