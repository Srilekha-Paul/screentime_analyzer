from tracker import track_apps
from database import save_usage
from analytics import show_report

def main():
    print("📱 Digital Detox Tracker Started...")
    
    usage_data = track_apps(duration=60)   # track for 60 seconds
    
    save_usage(usage_data)
    
    show_report(usage_data)

if __name__ == "__main__":
    main()