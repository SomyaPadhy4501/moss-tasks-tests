# Moss Tasks API tests

Run at 2026-11-28 13:27

## 0. Free checks

- Get a task that doesn't exist: 404 {"error":{"message":"No task with this id in this project","type":"not_found_error","code":"not_found_error","request_id":"fa1af25e2dd340248d1c9f9788f09345"}}
- Send a wrong environment type: 400 {"error":{"message":"environment must be {\"type\": \"browser\"}; v0 runs browser tasks only","type":"invalid_request_error","code":"invalid_request_error","request_id":"66a2fa820736401b885a80e4127814ee"}}

## 1. Easy fact

- Goal: Who created the Python programming language, and in what year was it first released?
- Expected: Guido van Rossum, 1991
- Status: **completed** 
- Answer: Python was created by **Guido van Rossum** and first released in **1991**, as Python 0.9.0.

Source: [Wikipedia, Python (programming language)](https://en.wikipedia.org/wiki/Python_(programming_language)#History).
- Total time: 18 s (waited in queue 0.0 s)
- Steps: 3, browser seconds: 16, traffic MB: None
- Cost cap: $0.1, cost: $0.046861 (model 0.046528, browser 0.0003333333333333333, traffic None)
- Task id: task_abf9bc9183d0424bb053f45557cc1ea9

## 2. Tiny budget ($0.01)

- Goal: Find the population of Paris, Berlin, Madrid and Rome, each from its own Wikipedia page.
- Expected: Stops with budget_exceeded, close to $0.01
- Status: **failed** {'code': 'budget_exceeded', 'message': 'Spent $0.02'}
- Answer: None
- Total time: 7 s (waited in queue 0.0 s)
- Steps: 1, browser seconds: 6, traffic MB: None
- Cost cap: $0.01, cost: $0.024208 (model 0.023875, browser 0.0003333333333333333, traffic None)
- Task id: task_d8fb3da328d147d48b09eeb4091fc9c4

## 3. Page that doesn't exist

- Goal: When was this company founded, and who founded it?
- Expected: Says the page doesn't exist
- Status: **completed** 
- Answer: I couldn’t verify a founding date or founder for **Zorblax Quantum Toaster Company**.

- The [supplied Wikipedia page](https://en.wikipedia.org/wiki/Zorblax_Quantum_Toaster_Company) states: “Wikipedia does not have an article with this exact name.”
- [Wikipedia’s search](https://en.wikipedia.org/w/index.php?search=Zorblax+Quantum+Toaster+Company&title=Special:Search&ns0=1) returned no matching results.
- An [exact-name DuckDuckGo search](https://duckduckgo.com/?q=%22Zorblax+Quantum+Toaster+Company%22) also returned no results; a broader search produced unrelated matches.

These results don’t prove the company does not exist, but they provide no reliable basis for naming its founder or founding date.
- Total time: 37 s (waited in queue 0.0 s)
- Steps: 6, browser seconds: 34, traffic MB: None
- Cost cap: $0.1, cost: $0.068836 (model 0.068503, browser 0.0003333333333333333, traffic None)
- Task id: task_09f94d5daef94e4aac79ec45905d18d8

## 4b. Two at once

- Goal: What is the capital of Australia?
- Expected: Canberra
- Status: **completed** 
- Answer: The capital of Australia is **Canberra**, as listed in the [Wikipedia article on Australia](https://en.wikipedia.org/wiki/Australia).
- Total time: 14 s (waited in queue 0.0 s)
- Steps: 3, browser seconds: 12, traffic MB: None
- Cost cap: $0.1, cost: $0.045087 (model 0.044754, browser 0.0003333333333333333, traffic None)
- Task id: task_18d69a2b1e3d497bbcac0e6238f5000b

## 4a. Two at once

- Goal: Who wrote the novel Dracula?
- Expected: Bram Stoker
- Status: **completed** 
- Answer: *Dracula* was written by **Bram Stoker**, as listed in the [Wikipedia article’s author field](https://en.wikipedia.org/wiki/Dracula).
- Total time: 17 s (waited in queue 0.0 s)
- Steps: 3, browser seconds: 15, traffic MB: None
- Cost cap: $0.1, cost: $0.053111 (model 0.052778, browser 0.0003333333333333333, traffic None)
- Task id: task_8761f787347b40189be8299b6977f06b

## 5. Cancel after 15 s

- Goal: Find the population of Paris, Berlin, Madrid and Rome, each from its own Wikipedia page.
- Expected: Ends cancelled soon after
- Status: **cancelled** 
- Answer: None
- Total time: 23 s (waited in queue 0.0 s)
- Steps: 4, browser seconds: 18, traffic MB: None
- Cost cap: $0.1, cost: $0.049734 (model 0.049401, browser 0.0003333333333333333, traffic None)
- Task id: task_ec42b3865feb49598eaea463aa8a9c9f

