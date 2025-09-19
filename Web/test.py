from intasend import APIService

API_PUBLISHABLE_KEY = 'ISPubKey_test_b8aaeaac-671f-4d5a-ba08-7a14be5c9f13'
API_TOKEN = 'ISSecretKey_test_f68474cf-6e05-41d3-ae13-1995d2302987'

service = APIService(token=API_TOKEN, publishable_key=API_PUBLISHABLE_KEY, test=True)

create_order = service.collect.mpesa_stk_push(phone_number=254708374149, email='test@gmail.com', amount=100,
                                            narrative='Purchase of items')

print(create_order)