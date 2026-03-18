import pandas as pd
import re

# This Regex pattern is designed to capture the common log format used in server logs. It extracts the IP address, timestamp, HTTP method, URL, status code, and response size from each log entry. The pattern assumes that the log entries are in a specific format, which is common for web server logs.
LOG_PATTERN =  r'^(\S+) - - \[([\w:/]+\s[+\-]\d{4})\] "(\S+)\s?(\S+)?\s?(\S+)?" (\d{3}) (\d+|-)'

def get_logs_df(file_path):
    data = []
    with open(file_path, 'r') as f:
        for line in f:
            match = re.search(LOG_PATTERN, line)
            if match:
                data.append({
                    'ip': match.group(1),
                    'timestamp': match.group(2),
                    'method': match.group(3),
                    'url': match.group(4),
                    'status': (match.group(6)),
                    'size': match.group(7)
                })
    
    df=pd.DataFrame(data)

    if df.empty:
        return {
            'logs_over_time_data': {},
            'status_counts': {},
            'top_urls': {}
        }
    
    return{
        'logs_over_time_data': df['timestamp'].value_counts().sort_index().to_dict(),
        'status_counts': df['status'].value_counts().to_dict(),
        'top_urls': df['url'].value_counts().head(10).to_dict()

    }

  
