import requests


class Railways:

    def Search(self, number):

        data = requests.get(f"http://localhost:3000/trains/getTrain?trainNo={number}")
        finalData = data.json()
        print(f'\nYour train no. is "{finalData['data']['train_no']}"')
        print(
            f'Train starts From "{finalData['data']['from_stn_name']}" station code -- {finalData['data']['from_stn_code']} --'
        )
        print(
            f'Final station is "{finalData['data']['to_stn_name']}" station code -- {finalData['data']['to_stn_code']} --'
        )
        print(f'Train Id "{finalData['data']['train_id']}"')
        print(
            f'Distance from "{finalData['data']['from_stn_name']}" To "{finalData['data']['to_stn_name']}" is {finalData['data']['distance_from_to']}\n\n'
        )

    def Search_Between_Stations(self, froms, to):

        data = requests.get(
            f"http://localhost:3000/trains/betweenStations?from={froms}&to={to}"
        )
        finalData = data.json()
        if type(finalData["data"]) == str:
            print("\n", finalData["data"], "\n")
            return
        for i in finalData["data"]:
            print(f"""         
Train No: {i["train_base"]['train_no']}
Train Name: {i["train_base"]['train_name']}
Starting station: {i["train_base"]['source_stn_code']}
Destination station: {i["train_base"]['dstn_stn_code']}
                  """)

    def Pnr(self):
        print("\nwe dont have a Working Pnr api Budget >> Choose another Option")

    def Train_Route(self, num):
        data = requests.get(f"http://localhost:3000/trains/getRoute?trainNo={num}")
        finalData = data.json()
        needed = finalData["data"]
        print("\n\n")
        for i in needed:

            print(f"""{i['source_stn_name']} -- {i['distance']}
                  
        | 
        v
                  """)
