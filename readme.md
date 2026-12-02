<p align="center">
  <img src="./_misc/ngs_title.jpg" alt="PSO2:NGS Logo"/>
</p>

# NGS Thai Patch (NEKO★FAMILY X tweaker)

ยินดีต้อนรับสู่โปรเจกต์แปลภาษาไทยสำหรับเกม **Phantasy Star Online 2: New Genesis (NGS)** เวอร์ชันญี่ปุ่น ภายใต้ความร่วมมือระหว่าง **NEKO★FAMILY** และเครื่องมือจาก **Arks-Layer (PSO2 Tweaker)** เพื่อช่วยให้ผู้เล่นชาวไทยเข้าถึงเนื้อเรื่องและระบบต่างๆ ภายในเกมได้ง่ายยิ่งขึ้น

- **Branch `TH_Reboot`**: ไฟล์แปลสำหรับ **PSO2: New Genesis (NGS)**
- **Branch `TH`**: ไฟล์แปลสำหรับ **PSO2 Classic**
- **สถานะการตรวจสอบ (CI)**: [![CircleCI](https://circleci.com/gh/Arks-Layer/PSO2ENPatchCSV/tree/TH_Reboot.svg?style=svg)](https://circleci.com/gh/Arks-Layer/PSO2ENPatchCSV/tree/TH_Reboot)

---

## 💬 การติดตั้งและติดตามแพตช์

สามารถดูข้อมูลการใช้งานและติดตามอัปเดตล่าสุดได้ที่ **[Discord NEKO★FAMILY](https://discord.gg/fkjXW9AJ6a)** ในหมวดหมู่ **NEKO★FAMILY X tweaker**

- **ข้อตกลงและวิธีติดตั้ง:** `#eula-ข้อตกลงการใช้งาน` และ `#วิธีการลงแพทไทย`
- **อัปเดตแพตช์และทริคเพิ่มเติม:** `#ติดตามแพท`, `#tweaker-patch` และ `#tips`

> [!NOTE]
> กรุณาอ่าน `#eula-ข้อตกลงการใช้งาน` และทำตามขั้นตอนล่าสุดใน `#วิธีการลงแพทไทย` ก่อนเริ่มใช้งานครับ

---

## 🐛 การแจ้งปัญหา (Reporting Issues)

หากพบคำแปลผิด บั๊ก หรือข้อความแสดงผลผิดปกติ สามารถแจ้งได้ตามช่องทางต่อไปนี้:

1. **Discord NEKO★FAMILY (แนะนำสำหรับผู้เล่นไทย):** แจ้งโดยตรงที่ห้อง `#แจ้งปัญหางานแปล` ใน **[Discord NEKO★FAMILY](https://discord.gg/fkjXW9AJ6a)** *(แนะนำให้แนบภาพหน้าจอและจุดที่พบเพื่อให้แก้ไขได้เร็วขึ้น)*
2. **GitHub Issues:** เปิด Issue โดยระบุชื่อ Branch นำหน้า เช่น `TH_Reboot: [รายละเอียดปัญหา]`
3. **Discord (Global):** สำหรับผู้ที่สื่อสารภาษาอังกฤษได้ สามารถแจ้งที่ [Phantasy Star Fleet Discord Server] ช่อง `#translation-reporting` *(ต้องมี Role JP)*

---

## 🤝 ร่วมช่วยงานแปล (Contributions)

ผู้ที่สนใจร่วมช่วยแปลหรือแก้ไขคำแปล สามารถอ่านคู่มือเริ่มต้นได้ที่ [How to contribute] และดูแนวทางการทำงานเพิ่มเติมที่หน้า [Wiki]

### ขั้นตอนการส่ง Pull Request (สำหรับผู้ใช้ Git)

1. **Fork** repository นี้ไปยังบัญชี GitHub ของคุณ
2. **Clone** และสร้าง Branch ใหม่จาก `TH_Reboot` *(หรือ `TH` สำหรับ PSO2 Classic)*:
   ```bash
   git clone -b TH_Reboot https://github.com/<your-username>/PSO2ENPatchCSV.git
   cd PSO2ENPatchCSV
   git checkout -b th/ชื่อ-branch-งานที่แก้
   ```
3. **ย้ายและแปลไฟล์ CSV:** หากไฟล์ยังอยู่ใน `Files/` ให้ย้ายไปที่ `Translated/` ก่อนแก้ไข *(เช่น `git mv Files/... Translated/...`)*
4. **Commit และ Push** ขึ้น Fork ของคุณ:
   ```bash
   git add .
   git commit -m "TH_Reboot: สรุปสิ่งที่แปลหรือแก้ไข"
   git push origin th/ชื่อ-branch-งานที่แก้
   ```
5. เปิด **Pull Request** บน GitHub โดยเลือก **Base branch เป็น `TH_Reboot`** *(ระวังอย่าเลือกเป็น `EN` หรือ `EN_Reboot`)* และตรวจสอบให้ผ่านสถานะ CircleCI

> [!IMPORTANT]
> **ข้อควรระวังก่อนแก้ไขไฟล์**
> - การแปลไฟล์ที่อยู่ในโฟลเดอร์ [`Files/`] **ต้องย้ายไฟล์ไปไว้ในโฟลเดอร์ `Translated/` ก่อนเริ่มแปลเสมอ** ([วิธี Move ไฟล์บน GitHub](https://github.com/blog/1436-moving-and-renaming-files-on-github))
> - รักษารูปแบบเครื่องหมายคำพูดสามอัน (`"""`) รวมถึงแท็กและตัวแปรภายในเกมไว้เหมือนเดิม โดยแก้ไขเฉพาะข้อความด้านในเท่านั้น
> - ตรวจสอบให้แน่ใจว่าไฟล์ผ่านการตรวจสอบของ CI และส่ง Pull Request ไปยัง Branch ที่ถูกต้อง (`TH_Reboot` สำหรับ NGS)

[`Files/`]: https://github.com/Arks-Layer/PSO2ENPatchCSV/tree/TH_Reboot/Files
[Phantasy Star Fleet Discord Server]: https://discord.gg/pso2
[Wiki]: https://github.com/Arks-Layer/PSO2ENPatchCSV/wiki
[How to contribute]: https://github.com/Arks-Layer/PSO2ENPatchCSV/wiki/How-to-contribute
