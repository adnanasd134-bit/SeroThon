import os
from zira import zedub
from zira.core.managers import edit_or_reply

# خريطة مستويات الفريمات في ملف Active.sav (بنظام Hex/Bytes)
FPS_MAP = {
    "60": b"\x06",
    "90": b"\x07",
    "120": b"\x08",
}

@zedub.zed_cmd(pattern="فريمات (60|90|120)$")
async def modify_active_sav(event):
    target_fps = event.pattern_match.group(1)
    reply = await event.get_reply_message()

    # التحقق من أنك قمت بالرد على ملف Active.sav
    if not reply or not reply.document:
        return await edit_or_reply(
            event, "**⚠️ يرجى الرد على ملف `Active.sav` بأمر مثل:** `.فريمات 120`"
        )

    file_name = reply.file.name or ""
    if not file_name.lower().endswith(".sav"):
        return await edit_or_reply(event, "**⚠️ الملف الذي رددت عليه ليس بصيغة `.sav`!**")

    status = await edit_or_reply(event, f"**⏳ جاري تعديل الملف لفتح {target_fps} فريم...**")
    
    # تحميل الملف إلى السيرفر
    input_path = await reply.download_media()
    output_path = f"Active_{target_fps}FPS.sav"

    try:
        with open(input_path, "rb") as f:
            data = bytearray(f.read())

        # البحث عن متغير FPSLevel في بايتات الملف
        key = b"FPSLevel"
        idx = data.find(key)

        if idx == -1:
            await status.edit("**❌ لم يتم العثور على إعدادات الفريمات (FPSLevel) داخل هذا الملف!**")
        else:
            # في بنية ملفات UE4 SaveGame، تقع القيمة الفعلية بعد اسم المتغير ونوعه (IntProperty)
            prop_type = b"IntProperty"
            prop_idx = data.find(prop_type, idx)
            
            if prop_idx != -1:
                # القيمة تكون بعد IntProperty بـ 9 بايتات في بنية ملفات ببجي
                value_offset = prop_idx + len(prop_type) + 9
                if value_offset < len(data):
                    data[value_offset] = FPS_MAP[target_fps][0]
                    
                    with open(output_path, "wb") as out:
                        out.write(data)
                    
                    await event.client.send_file(
                        event.chat_id,
                        output_path,
                        caption=f"✅ **تم تعديل الملف بنجاح إلى {target_fps} FPS!**\n📥 انقله إلى مسار `SaveGames` في اللعبة.",
                        reply_to=reply.id,
                    )
                    await status.delete()
                else:
                    await status.edit("**❌ بنية الملف غير متوافقة مع الإزاحة القياسية.**")
            else:
                await status.edit("**❌ تعذر تحديد نوع المتغير البرمجي داخل الملف.**")

    except Exception as e:
        await status.edit(f"**❌ حدث خطأ أثناء المعالجة:** `{str(e)}`")
    
    finally:
        # تنظيف الملفات المؤقتة من السيرفر
        if os.path.exists(input_path):
            os.remove(input_path)
        if os.path.exists(output_path):
            os.remove(output_path)

