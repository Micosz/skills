## Gemini Antigravity Integration
- Plugin root ของ EGM อยู่ที่ `~/.gemini/config/plugins/wa/vendors/egm` (`agents/`, `resources/`, `skills/` อยู่ใต้โฟลเดอร์นี้ทั้งหมด)
- เมื่อต้องส่ง Goldfish subagent รีวิวแบบ fresh context ให้ใช้เครื่องมือ `invoke_subagent` จาก main agent โดยตรงแบบขนาน (direct parallel dispatch; ไม่ต้องผ่าน `egm-synthesizer` เพราะ subagent ไม่ควรซ้อน subagent):
  - ใช้ `TypeName: "research"` (เป็น read-only sandbox แยกบริบทใหม่ ตรงตามกฎ Goldfish Isolation)
  - สั่งใน `Prompt` ให้ subagent อ่านไฟล์ persona ที่ `~/.gemini/config/plugins/wa/vendors/egm/agents/<persona>.md` ก่อนเริ่มตรวจ
- สำหรับ `egm-bootstrap` ให้ main agent ใช้ `invoke_subagent` (`TypeName: "research"`) สำรวจโฟลเดอร์ แล้วให้ main agent เป็นผู้เขียนไฟล์ `README.md` เอง
- เขียนเอกสารออกแบบ รายงาน และไฟล์ผลลัพธ์ลงใน workspace ของผู้ใช้ (หรือโฟลเดอร์ที่ระบุใน `EGM artifact directory:` ของ `GEMINI.md` / `AGENTS.md`)
