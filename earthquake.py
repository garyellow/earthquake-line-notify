import os
import sys

from dotenv import load_dotenv
from linebot.v3.messaging import (
    ApiClient,
    ApiException,
    Configuration,
    MessagingApi,
    PushMessageRequest,
    Sender,
    TextMessage,
)

load_dotenv()

configuration = Configuration(access_token=os.environ["LINE_CHANNEL_ACCESS_TOKEN"])

with ApiClient(configuration) as api_client:
    api_instance = MessagingApi(api_client)

    push_message_request = PushMessageRequest(
        to=os.environ["USER_ID"],
        messages=[
            TextMessage(
                text=f"{sys. argv[1]}級地震將於{sys.argv[2]}秒後抵達!",
                sender=Sender(
                    name="地震播報員",
                    iconUrl="https://spy-family.net/tvseries/assets/img/special/episode9/04.png",
                ),
                quickReply=None,
                quoteToken=None,
            )
        ],
        notificationDisabled=False,
        customAggregationUnits=None,
    )

    try:
        api_instance.push_message(push_message_request)
    except ApiException as e:
        print(f"Exception when calling MessagingApi->push_message: {e}")
