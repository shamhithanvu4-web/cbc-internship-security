# day-08/xss.py  - run:  python day-08/xss.py
import html

comment = '<script>alert("hacked")</script> Nice post!'
unsafe_page = f"<p>{comment}</p>"
safe_page = f"<p>{html.escape(comment)}</p>"
print("Unsafe HTML:", unsafe_page)
print("Safe HTML  :", safe_page)
print("Browser runs a script in the unsafe page:", "<script>" in unsafe_page)
print("Browser runs a script in the safe page  :", "<script>" in safe_page)
print("Extra shield, send this header: Content-Security-Policy: default-src 'self'")