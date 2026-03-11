import matplotlib.pyplot as plt

def show_report(usage_data):
    
    apps = list(usage_data.keys())
    times = list(usage_data.values())

    print("\n📊 Usage Report")
    for app, time_used in usage_data.items():
        print(f"{app} : {time_used} seconds")

    plt.figure()
    plt.bar(apps[:10], times[:10])
    plt.xticks(rotation=45)
    plt.title("Top App Usage")
    plt.xlabel("Applications")
    plt.ylabel("Time (seconds)")
    plt.tight_layout()
    plt.show()