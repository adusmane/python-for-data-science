import time
from datetime import datetime

current_time = time.time()
formatted_time = f"{current_time:,.4f}"
scientific_notation = f"{current_time:.2e}"

print(f"Seconds since January 1, 1970: {formatted_time} or {scientific_notation} in scientific notation")

date_obj = datetime.fromtimestamp(current_time)
formatted_date = date_obj.strftime("%b %d %Y")

print(formatted_date)
