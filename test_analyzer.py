from analyzer import analyze_log

def test_error_count():
    result = analyze_log("sample.log")
    assert result["ERROR"] == 3

def test_warn_count():
    result = analyze_log("sample.log")
    assert result["WARN"] == 2

def test_info_count():
    result = analyze_log("sample.log")
    assert result["INFO"] == 5