from modules.ai_detector import predict_url


print("""

====================
 PhishGuard AI
====================

1. URL Scan

""")


url=input(
"Enter URL: "
)


result=predict_url(url)


print(
"\nResult:",
result
)
