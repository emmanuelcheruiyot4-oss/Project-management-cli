from utils.storage import save_data, load_data



def test_save_and_load():

    data = {

        "users": [
            {
                "id":1,
                "name":"Alex"
            }
        ],

        "projects": [],

        "tasks":[]

    }


    save_data(data)


    result = load_data()


    assert result["users"][0]["name"] == "Alex"