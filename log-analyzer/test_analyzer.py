from analyzer import analyze_log

def test_error_count():
    result = analyze_log("sample.log")
    assert result["ERROR"] == 3

def test_warn_count():
    result = analyze_log("sample.log")
    assert result["WARN"] == 1

def test_info_count():
    result = analyze_log("sample.log")
    assert result["INFO"] == 4

def test_total_count():
    result = analyze_log("sample.log")
    total_count = result["ERROR"] + result["WARN"] + result["INFO"]
    assert total_count == 8

def test_empty_log(tmp_path):
    log_file = tmp_path / "empty.log"
    log_file.write_text("")
    result = analyze_log(log_file)
    assert result["ERROR"] == 0
    assert result["WARN"] == 0
    assert result["INFO"] == 0


def test_error_word_in_message_is_not_an_error(tmp_path):
    log = tmp_path / "tricky.log"
    log.write_text("2026-10-12 08:00:01 INFO  No ERROR detected\n")
    assert analyze_log(str(log)) == {"INFO": 1, "WARN": 0, "ERROR": 0}

def test_blank_line(tmp_path):
    log = tmp_path / "blank.log"
    log.write_text("2026-10-12 08:00:01 INFO  Robot started\n\n2026-10-12 08:00:05 ERROR Sensor timeout\n")
    assert analyze_log(str(log)) == {"INFO": 1, "WARN": 0, "ERROR": 1}