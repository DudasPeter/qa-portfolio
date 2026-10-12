def analyze_log(file_path):
    error_count = 0
    warn_count = 0
    info_count = 0

    with open(file_path) as file:
        for line in file:
            if "ERROR" in line:
                print(line.strip())
                error_count += 1
            elif "WARN" in line:
                warn_count += 1
            else:
                info_count += 1

    return {"INFO": info_count, "WARN": warn_count, "ERROR": error_count}


if __name__ == "__main__":
    print(analyze_log("sample.log"))

#checking empty log file output should be {'INFO': 0, 'WARN': 0, 'ERROR': 0}
print(analyze_log("empty.log"))