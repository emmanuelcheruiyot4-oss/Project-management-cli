from unittest.mock import patch
from cli.commands import add_user
from utils.storage import load_data



class MockArgs:

    name = "Alex"
    email = "alex@email.com"



def test_cli_add_user():

    args = MockArgs()


    add_user(args)


    data = load_data()


    assert data["users"][0]["name"] == "Alex"