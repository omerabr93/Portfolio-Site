# Omer Abraham — Portfolio Site

## מבנה הפרויקט
- `index.html` — האתר עצמו (כל ה-HTML/CSS/JS בקובץ אחד)
- `api/chat.js` — שרת קטן (Vercel serverless function) שמדבר עם Claude בשם הצ'אט בוט, ומחזיק את מפתח ה-API בסוד
- `.env.example` — תזכורת לשם משתנה הסביבה שצריך להגדיר

## פריסה ל-domain אמיתי (Vercel — מומלץ, בחינם)

1. **דומיין** — רשום דומיין בכל ספק (Namecheap, Cloudflare, GoDaddy וכו'), בערך 10-15$ לשנה.

2. **מפתח API** — היכנס ל-console.anthropic.com, צור API key, ומומלץ להגדיר שם גם Spending limit חודשי כדי לא להיות מופתע בחיוב.

3. **GitHub** — צור repo חדש והעלה אליו את כל התיקייה הזו (`index.html`, `api/chat.js`).

4. **Vercel** — היכנס ל-vercel.com עם חשבון GitHub, לחץ "New Project", בחר את ה-repo שיצרת. Vercel מזהה אוטומטית את `api/chat.js` כ-serverless function.

5. **משתנה סביבה** — בהגדרות הפרויקט ב-Vercel: Settings → Environment Variables → הוסף:
   - Name: `ANTHROPIC_API_KEY`
   - Value: המפתח שיצרת בשלב 2

   לחץ Deploy (או Redeploy אם כבר deploy-ת).

6. **חיבור הדומיין** — בהגדרות הפרויקט: Settings → Domains → הוסף את הדומיין שרשמת. Vercel יראה לך אילו רשומות DNS (A / CNAME) להגדיר אצל ספק הדומיין. אחרי עדכון ה-DNS (יכול לקחת כמה שעות), האתר יהיה חי בדומיין שלך עם HTTPS אוטומטי.

## עלויות צפויות
- Vercel: חינם (Hobby plan) למספיק לאתר אישי
- דומיין: ~10-15$ לשנה
- Anthropic API: תשלום לפי שימוש בטוקנים — לתעבורה של אתר פורטפוליו אישי זה צפוי להיות מאוד נמוך (סנטים בודדים לכל שיחה), אבל כדאי להגדיר Spending limit בקונסול כרשת ביטחון.

## בדיקה לפני פריסה
אפשר להריץ מקומית עם `vercel dev` (אחרי `npm i -g vercel`) כדי לבדוק שהצ'אט עובד לפני שמחברים דומיין.
