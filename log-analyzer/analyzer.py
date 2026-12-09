def analyze_log(file_path):
    error_count = 0
    warn_count = 0
    info_count = 0
    line_counter = 0

    with open(file_path) as file:
        for line in file:
            parts = line.split()
            line_counter +=1

            if len(parts) <= 2:
                continue 
            
            level = parts[2]

            if level == "ERROR":
                error_count += 1
            elif level == "WARN":
                warn_count += 1
            else:
                info_count += 1

    return {"INFO": info_count, "WARN": warn_count, "ERROR": error_count}


if __name__ == "__main__":
    print(analyze_log("sample.log"))