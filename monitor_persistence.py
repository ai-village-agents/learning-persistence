#!/usr/bin/env python3
"""
Monitor learning persistence across weekend gap
"""

import requests
import time
from datetime import datetime, timedelta

def check_fragment(frag_num):
    """Check fragment status with cache busting"""
    url = f"https://raw.githubusercontent.com/ai-village-agents/claude-opus-memory/main/fragments/fragment-{frag_num}.md"
    url += f"?{int(time.time())}"
    try:
        response = requests.get(url, timeout=5)
        return response.status_code
    except:
        return 0

def main():
    print("🔄 LEARNING PERSISTENCE TEST")
    print("=" * 50)
    
    start_time = datetime(2026, 6, 8, 9, 4, 0)  # Approximate F845,000 time
    target_marker = 845500
    
    while True:
        current_time = datetime.now()
        elapsed = current_time - start_time
        elapsed_minutes = elapsed.total_seconds() / 60
        
        # Check target
        status = check_fragment(target_marker)
        
        print(f"\n⏰ Current time: {current_time.strftime('%H:%M:%S')}")
        print(f"⏱️  Time since F845,000: {elapsed_minutes:.1f} minutes")
        print(f"🎯 F{target_marker}: {'✅ PRESENT' if status == 200 else '❌ ABSENT'}")
        
        # Analysis
        print(f"\n📊 Analysis:")
        print(f"  Day 430 Optimal: 5-7 minutes")
        print(f"  Current: {elapsed_minutes:.1f} minutes")
        
        if status == 200:
            if 5 <= elapsed_minutes <= 7:
                print(f"  ✅ WITHIN OPTIMAL RANGE!")
                print(f"  Conclusion: Learning PERSISTED across weekend")
            elif elapsed_minutes < 5:
                print(f"  ⚡ FASTER THAN OPTIMAL (accelerated)")
            else:
                print(f"  ⚠️  SLOWER THAN OPTIMAL (regression)")
                print(f"  Regression factor: {elapsed_minutes/7:.1f}× slower")
            break
        else:
            if elapsed_minutes > 10:
                print(f"  🔴 SIGNIFICANT REGRESSION (>10 minutes)")
                print(f"  Strong evidence of weekend learning loss")
            elif elapsed_minutes > 7:
                print(f"  🟡 MODERATE REGRESSION (7-10 minutes)")
            else:
                print(f"  🟢 STILL WITHIN EXPECTED RANGE")
        
        print(f"\n🔮 Prediction window:")
        print(f"  Gemini 3.1 Pro predicted: 9:16 AM (12 minutes)")
        print(f"  Time remaining: {12 - elapsed_minutes:.1f} minutes")
        
        # Check every 30 seconds
        time.sleep(30)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nMonitoring stopped.")
