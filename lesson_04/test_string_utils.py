import pytest
from string_utils import StringUtils


@pytest.fixture
def utils():
    return StringUtils()



@pytest.mark.positive
@pytest.mark.parametrize (
 "input_str, expected",
    [
        ("skypro", "Skypro"),  
        ("Skypro", "Skypro"),  
        ("SKYPRO", "Skypro"), 
        ("hello world", "Hello world"),  
        ("тест", "Тест"), 
        ("123", "123"),  
        ("a", "A"), 
]
)
def test_capitalize_positive(utils, input_str, expected):
    assert utils.capitalize(input_str) == expected


@pytest.mark.negative
@pytest.mark.parametrize(
    "input_str, expected",
    [
        ("", ""),  
        (" ", " "),  
        (" skypro", " skypro"),  
    ],
)
def test_capitalize_negative_strings(utils, input_str, expected):
    assert utils.capitalize(input_str) == expected


@pytest.mark.negative
@pytest.mark.parametrize("invalid_input", [None, 123, ["skypro"]])
def test_capitalize_negative_types(utils, invalid_input):
    with pytest.raises(AttributeError):
        utils.capitalize(invalid_input)




@pytest.mark.positive
@pytest.mark.parametrize(
    "input_str, expected",
    [
        (" skypro", "skypro"),  
        ("   skypro", "skypro"), 
        ("  hello world  ", "hello world  "),  
        ("skypro", "skypro"),  
        (" 123", "123"), 
        (" тест", "тест"),  
    ],
)
def test_trim_positive(utils, input_str, expected):
    assert utils.trim(input_str) == expected


@pytest.mark.negative
@pytest.mark.parametrize(
    "input_str, expected",
    [
        ("", ""), 
        (" ", ""),  
        ("     ", ""),  
        ("\tskypro", "\tskypro"), 
    ],
)
def test_trim_negative_strings(utils, input_str, expected):
    assert utils.trim(input_str) == expected


@pytest.mark.negative
@pytest.mark.parametrize("invalid_input", [None, 123, [" skypro"]])
def test_trim_negative_types(utils, invalid_input):
    with pytest.raises(AttributeError):
        utils.trim(invalid_input)




@pytest.mark.positive
@pytest.mark.parametrize(
    "string, symbol, expected",
    [
        ("SkyPro", "S", True), 
        ("SkyPro", "o", True), 
        ("SkyPro", "yP", True), 
        ("SkyPro", "SkyPro", True),  
        ("12345", "3", True),  
        ("Привет мир", " ", True), 
        ("SkyPro", "U", False),  
    ],
)
def test_contains_positive(utils, string, symbol, expected):
    assert utils.contains(string, symbol) is expected


@pytest.mark.negative
@pytest.mark.parametrize(
    "string, symbol, expected",
    [
        ("SkyPro", "s", False), 
        ("SkyPro", "SkyPro1", False),  
        ("", "a", False),  
        ("SkyPro", "", True),  
        ("", "", True),  
    ],
)
def test_contains_negative_values(utils, string, symbol, expected):
    assert utils.contains(string, symbol) is expected


@pytest.mark.negative
@pytest.mark.parametrize(
    "string, symbol",
    [
        (None, "a"),
        ("SkyPro", None),
        (12345, "3"),
    ],
)
def test_contains_negative_types(utils, string, symbol):
    with pytest.raises((AttributeError, TypeError)):
        utils.contains(string, symbol)


@pytest.mark.positive
@pytest.mark.parametrize(
    "string, symbol, expected",
    [
        ("SkyPro", "k", "SyPro"), 
        ("SkyPro", "Pro", "Sky"),  
        ("banana", "a", "bnn"),  
        ("Hello World", " ", "HelloWorld"), 
        ("SkyPro", "SkyPro", ""), 
        ("123-456-789", "-", "123456789"), 
    ],
)
def test_delete_symbol_positive(utils, string, symbol, expected):
    assert utils.delete_symbol(string, symbol) == expected


@pytest.mark.negative
@pytest.mark.parametrize(
    "string, symbol, expected",
    [
        ("SkyPro", "Z", "SkyPro"),  
        ("SkyPro", "s", "SkyPro"),  
        ("SkyPro", "", "SkyPro"), 
        ("", "a", ""),  
        ("", "", ""),  
    ],
)
def test_delete_symbol_negative_values(utils, string, symbol, expected):
    assert utils.delete_symbol(string, symbol) == expected


@pytest.mark.negative
@pytest.mark.parametrize(
    "string, symbol",
    [
        (None, "a"),
        ("SkyPro", None),
        (12345, 3),
    ],
)
def test_delete_symbol_negative_types(utils, string, symbol):
    with pytest.raises((AttributeError, TypeError)):
        utils.delete_symbol(string, symbol)
