from email import message_from_string


def analyze(header):

    result=[]

    msg=message_from_string(header)

    auth=msg.get(
    "Authentication-Results"
    )


    if auth:

        if "spf=fail" in auth:
            result.append("SPF Failed")

        if "dkim=fail" in auth:
            result.append("DKIM Failed")


    return result
