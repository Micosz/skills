# แผนภาพ draw.io

สร้าง mxfile → diagram → mxGraphModel → root พร้อม mxCell id="0" และ id="1" parent="0" ใช้ id ไม่ซ้ำ วาง vertex พร้อม mxGeometry กำหนดตำแหน่งและขนาด เชื่อม edge ด้วย source และ target พร้อม mxGeometry relative="1" as="geometry" เข้ารหัสอักขระ XML ในป้ายข้อความ

เรียงเส้นทางหลักจากซ้ายไปขวา แยกระบบภายนอกและกลุ่มเครือข่าย ใช้เส้นหักมุม ระบุ protocol หรือข้อมูลบนเส้นเมื่อช่วยให้เข้าใจ เก็บหน้าอื่นและ id เดิมเมื่อแก้ไฟล์

เปิด XML ด้วย parser ตรวจ parent และปลายเส้นทุกเส้นว่ามีจริง ตรวจกล่องทับกันและเส้นผ่านข้อความจากภาพ render เมื่อมี draw.io CLI ส่งออกด้วย drawio -x -f png -o preview.png diagram.drawio หากตรวจได้เฉพาะ XML ให้บอกขอบเขตที่ตรวจ
