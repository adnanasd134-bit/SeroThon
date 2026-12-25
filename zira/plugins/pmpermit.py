import datetime
from telethon import events, functions
from . import zedub
from ..core.managers import edit_or_reply
from ..sql_helper import pmpermit_sql
from ..sql_helper.globals import addgvar, delgvar, gvarstatus

plugin_category = "الحماية"
WARNS = {}

@zedub.zed_cmd(pattern="تفعيل الحماية$")
async def enable_pm(event):
    if gvarstatus("PMPERMIT") == "true":
        return await edit_or_reply(event, "**- حماية الخاص مفعّلة بالفعل ✅**")
    addgvar("PMPERMIT", "true")
    await edit_or_reply(event, "**- تم تفعيل حماية الخاص لسورس شيرو بنجاح 🛡️**")

@zedub.zed_cmd(pattern="تعطيل الحماية$")
async def disable_pm(event):
    if gvarstatus("PMPERMIT") != "true":
        return await edit_or_reply(event, "**- حماية الخاص معطّلة بالفعل ❌**")
    delgvar("PMPERMIT")
    await edit_or_reply(event, "**- تم تعطيل حماية الخاص 🔓**")

@zedub.zed_cmd(pattern="(قبول|سماح)$")
async def approve_pm(event):
    if not event.is_private:
        return await edit_or_reply(event, "**- استخدم هذا الأمر في المحادثة الخاصة فقط.**")
    user = await event.get_chat()
    if pmpermit_sql.is_approved(user.id):
        return await edit_or_reply(event, "**- هذا المستخدم مسموح له بمراسلتك مسبقاً ✅**")
    date = datetime.datetime.now().strftime("%Y-%m-%d")
    pmpermit_sql.approve(user.id, user.first_name, date, user.username, "موافقة يدوية")
    WARNS.pop(user.id, None)
    await edit_or_reply(event, f"**- تم السماح لـ [{user.first_name}](tg://user?id={user.id}) بمراسلتك ✅**")

@zedub.zed_cmd(pattern="رفض$")
async def disapprove_pm(event):
    if not event.is_private:
        return await edit_or_reply(event, "**- استخدم هذا الأمر في المحادثة الخاصة فقط.**")
    user = await event.get_chat()
    if pmpermit_sql.is_approved(user.id):
        pmpermit_sql.disapprove(user.id)
    await edit_or_reply(event, f"**- تم رفض وحظر [{user.first_name}](tg://user?id={user.id}) 🚫**")
    await zedub(functions.contacts.BlockRequest(user.id))

@zedub.on(events.NewMessage(incoming=True, func=lambda e: e.is_private))
async def pm_guard(event):
    if gvarstatus("PMPERMIT") != "true":
        return
    sender = await event.get_sender()
    if not sender or sender.bot or sender.contact or sender.is_self:
        return
    if pmpermit_sql.is_approved(sender.id):
        return

    count = WARNS.get(sender.id, 0) + 1
    WARNS[sender.id] = count

    if count >= 4:
        await event.reply("**- تم حظرك تلقائياً لتجاوزك عدد التحذيرات المسموح به 🚫**")
        await zedub(functions.contacts.BlockRequest(sender.id))
        WARNS.pop(sender.id, None)
    else:
        await event.reply(
            f"**⚠️ تنبيه حماية سورس شيرو (SeroThon)**\n\n"
            f"- يرجى عدم إرسال رسائل متكررة حتى يتم الرد عليك.\n"
            f"- التحذير: **{count} من 3** (سيتم حظرك تلقائياً عند التحذير الرابع)."
        )
