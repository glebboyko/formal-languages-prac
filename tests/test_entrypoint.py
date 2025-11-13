from unittest.mock import patch, MagicMock

from main import main


@patch('builtins.input', return_value='ab + c.aba. ∗ .bac. + . + ∗ a 2')
@patch('builtins.print')
def test_main_true(mocked_print: MagicMock, mocked_input: MagicMock):
    main()

    mocked_input.assert_called_once_with()
    mocked_print.assert_called_once_with('YES')


@patch('builtins.input', return_value='acb..bab.c. ∗ .ab.ba. + . + ∗a. a 0')
@patch('builtins.print')
def test_main_false(mocked_print: MagicMock, mocked_input: MagicMock):
    main()

    mocked_input.assert_called_once_with()
    mocked_print.assert_called_once_with('NO')
