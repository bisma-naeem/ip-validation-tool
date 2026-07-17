def analyze_ip_data(df):
    """
    Analyze semiconductor IP validation dataset.
    Returns engineering insights.
    """

    insights = []

    hottest = df["Temperature"].max()
    avg_power = round(df["Power"].mean(), 2)
    avg_voltage = round(df["Voltage"].mean(), 2)

    insights.append(f"Highest Temperature: {hottest} °C")
    insights.append(f"Average Voltage: {avg_voltage} V")
    insights.append(f"Average Power: {avg_power} W")

    failure_by_ip = (
        df[df["Status"] == "Fail"]
        .groupby("IP_Name")
        .size()
        .sort_values(ascending=False)
    )

    if not failure_by_ip.empty:
        insights.append(
            f"Most failing IP: {failure_by_ip.index[0]}"
        )

    return insights