import pandas as pd
import random

data = []
ip_types = ["SRAM", "FLASH", "ADC", "CPU", "GPIO"]

for i in range(500):
    ip_name = random.choice(ip_types) + "_" + str(i)

    voltage = round(random.uniform(0.8, 1.5), 2)
    temperature = random.randint(20, 120)
    power = round(random.uniform(1.0, 5.0), 2)
    delay = round(random.uniform(0.5, 3.0), 2)

    status = "Pass"

    if temperature > 90 or power > 4.2:
        status = "Fail"

    data.append([ip_name, voltage, temperature, power, delay, status])

df = pd.DataFrame(
    data,
    columns=["IP_Name", "Voltage", "Temperature", "Power", "Delay", "Status"]
)

df.to_csv("data/ip_test_data.csv", index=False)

print("Dataset generated successfully!")