import logging


logging.basicConfig(

filename=
"/var/log/phishguard.log",

level=logging.INFO

)


def send_alert(url,result):


    logging.info(

    f"""
    PHISHGUARD ALERT

    URL:
    {url}

    RESULT:
    {result}
    """

    )
