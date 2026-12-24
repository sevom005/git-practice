import os

from dotenv import load_dotenv
from abc import ABC, abstractmethod

load_dotenv()

api_key_server = os.getenv("API_KEY")



# ---                                       Parent Class               **************
class BaseAIModel(ABC):
    def __init__(self, name):
        self.name = name
        self.__nOfRequest = 0
        self.__tOfCost = 0
        
    @abstractmethod
    def generate_response(self, text):
        pass

    def __str__(self):
        return f"Model Name is {self.name} Price for 1000 Token is {self.token_price}$"

    # --                                   nOfRequest
    @property
    def nOfRequest(self):
        return self.__nOfRequest
    
    @nOfRequest.setter
    def nOfRequest(self, nOfRequest_setFunction):
        if nOfRequest_setFunction >= 0:
           self.__nOfRequest = nOfRequest_setFunction
        else: 
            print("The Request can't be smaller than 0")


    # --                                    tOfCost
    @property
    def tOfCost(self):
        return self.__tOfCost
    
    @tOfCost.setter
    def tOfCost(self, tOfCost_setFunction):
        if tOfCost_setFunction >= 0:
           self.__tOfCost = tOfCost_setFunction
        else: 
            print("The Total cost can't be smaller than 0")




# ---                                        Child Class                   *********
class CloudModel(BaseAIModel):
    def __init__(self, name, api_key_obj, token_price_per1000=2.5):
        super().__init__(name)
        self.__api_key = api_key_obj
        self.token_price = token_price_per1000

        
    # --                        Estamaiting the prompt's tokens Value.
    def estimate_tokens(self, text):
        self.token = len(text.split())
        price_current_prompt = (self.token/1000) * self.token_price
        return price_current_prompt

    # --                         Generating The Response.
    def generate_response(self, text):
        if self.__api_key == api_key_server:

            # calling the Estamating Function.
            self.estimated_value = self.estimate_tokens(text)

            # counting The Requests and Addition the Cost.
            self.nOfRequest += 1
            self.tOfCost += self.estimated_value

            # printing the Answer and the Status and NOfRequest and Total Cost.
            print("Hello <The Answer is here>")
            print(f"for {self.token} token the price is {self.estimated_value}$")
            print(f"You have sent ({self.nOfRequest}) Request and total cost is ({self.tOfCost})$\n")

        else:
            print(f"The API_KEY({self.__api_key}) is wrong with that ({api_key_server})")