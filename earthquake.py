import argparse
import os
import sys
from datetime import datetime, timedelta, timezone
from urllib.parse import urlencode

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

INTENSITY_VALUES = ("0", "1", "2", "3", "4", "5-", "5+", "6-", "6+", "7")
INTENSITY_LABELS = {
    "5-": "5弱",
    "5+": "5強",
    "6-": "6弱",
    "6+": "6強",
}


def parse_intensity(value: str) -> str:
    if value not in INTENSITY_VALUES:
        allowed = "、".join(INTENSITY_VALUES)
        raise argparse.ArgumentTypeError(f"震度必須是：{allowed}")
    return value


def format_intensity(value: str) -> str:
    return INTENSITY_LABELS.get(value, f"{value}級")


def parse_arguments(arguments: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Send an earthquake alert through LINE.")
    parser.add_argument("--epicenter-lat", type=float, required=True)
    parser.add_argument("--epicenter-lon", type=float, required=True)
    parser.add_argument("--depth", type=float, required=True)
    parser.add_argument("--magnitude", type=float, required=True)
    parser.add_argument("--max-intensity", type=parse_intensity, required=True)
    parser.add_argument("--local-intensity", type=parse_intensity, required=True)
    parser.add_argument("--arrival-time", type=int, required=True)
    parser.add_argument("--remaining-time", type=int, required=True)
    args = parser.parse_args(arguments)

    if not -90 <= args.epicenter_lat <= 90:
        parser.error("--epicenter-lat must be between -90 and 90")
    if not -180 <= args.epicenter_lon <= 180:
        parser.error("--epicenter-lon must be between -180 and 180")
    if args.depth < 0:
        parser.error("--depth cannot be negative")
    if args.magnitude < 0:
        parser.error("--magnitude cannot be negative")
    if args.remaining_time < 0:
        parser.error("--remaining-time cannot be negative")
    return args


def format_number(value: float) -> str:
    return f"{value:g}"


def google_maps_url(latitude: float, longitude: float) -> str:
    query = urlencode({"api": "1", "query": f"{latitude:g},{longitude:g}"})
    return f"https://www.google.com/maps/search/?{query}"


def format_arrival_time(timestamp: int) -> str:
    taiwan_timezone = timezone(timedelta(hours=8))
    arrival = datetime.fromtimestamp(timestamp, tz=taiwan_timezone)
    return arrival.strftime("%Y/%m/%d %H:%M:%S")


def build_message(args: argparse.Namespace) -> str:
    return "\n".join(
        [
            "🚨 地震速報",
            f"🔺 震度 {format_intensity(args.local_intensity)}",
            f"⏱️ 剩餘 {args.remaining_time} 秒抵達",
            "",
            f"震央座標：{args.epicenter_lat:g}, {args.epicenter_lon:g}",
            f"深度　　：{format_number(args.depth)} 公里",
            f"規模　　：{format_number(args.magnitude)}",
            f"最大震度：{format_intensity(args.max_intensity)}",
            f"抵達時間：{format_arrival_time(args.arrival_time)}",
            f"震央位置：{google_maps_url(args.epicenter_lat, args.epicenter_lon)}",
        ]
    )


def send_message(message: str) -> None:
    load_dotenv()
    configuration = Configuration(access_token=os.environ["LINE_CHANNEL_ACCESS_TOKEN"])
    request = PushMessageRequest(
        to=os.environ["USER_ID"],
        messages=[
            TextMessage(
                text=message,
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
        with ApiClient(configuration) as api_client:
            MessagingApi(api_client).push_message(request)
    except ApiException as error:
        print(f"Exception when calling MessagingApi->push_message: {error}", file=sys.stderr)
        raise


def main() -> None:
    args = parse_arguments(sys.argv[1:])
    send_message(build_message(args))


if __name__ == "__main__":
    main()
