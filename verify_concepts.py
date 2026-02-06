import requests
import json

try:
    response = requests.get("http://localhost:8000/api/concepts")
    if response.status_code == 200:
        data = response.json()
        print(f"Status: OK")
        
        if "groups" in data:
            groups = data['groups']
            print(f"Total Concept Groups: {len(groups)}")
            
            all_correct = True
            total_problems = 0
            
            # groups is likely a list of {name: ..., problems: ...} or a dict
            if isinstance(groups, dict):
                iterator = groups.items()
            elif isinstance(groups, list):
                # Convert list to dict for easier checking if needed, or just iterate
                iterator = [(g['group'], g['problems']) for g in groups]
            else:
                print(f"Unknown groups type: {type(groups)}")
                iterator = []

            for concept_name, problems in iterator:
                total_problems += len(problems)
                if len(problems) != 50:
                    print(f"Error: {concept_name} has {len(problems)} problems")
                    all_correct = False
                else:
                    # print(f"Verified: {concept_name} has 50 problems")
                    pass
            
            if all_correct:
                print("SUCCESS: All categories have 50 problems.")
                print(f"Total problems verified: {total_problems}")
        else:
            print("Error: 'groups' key not found in response")
            print(f"Keys found: {list(data.keys())}")
    else:
        print(f"Error: Status code {response.status_code}")
        print(response.text)
except Exception as e:
    print(f"Connection failed: {e}")
