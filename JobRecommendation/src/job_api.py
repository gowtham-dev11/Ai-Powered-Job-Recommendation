# from apify_client import ApifyClient
# import os 
# from dotenv import load_dotenv
# load_dotenv()

# apify_client = ApifyClient(os.getenv("APIFY_API_TOKEN"))

# # Fetch LinkedIn jobs based on search query and location
# def fetch_linkedin_jobs(search_query, location = "india", rows=60):
#     run_input = {
#             "title": search_query,
#             "location": location,
#             "rows": rows,
#             "proxy": {
#                 "useApifyProxy": True,
#                 "apifyProxyGroups": ["RESIDENTIAL"],
#             }
#         }
#     run = apify_client.actor("BHzefUZlZRKWxkTck").call(run_input=run_input)
#     jobs = list(apify_client.dataset(run["defaultDatasetId"]).iterate_items())
#     return jobs


# # Fetch Naukri jobs based on search query and location
# def fetch_naukri_jobs(search_query, location = "india", rows=60):
#     # run_input = {
#     #     "keyword": search_query,
#     #     "maxJobs": 60,
#     #     "freshness": "all",
#     #     "sortBy": "relevance",
#     #     "experience": "all",
#     # }
#     # run = apify_client.actor("alpcnRV9YI9lYVPWk").call(run_input=run_input)
#     run_input = {
#     "searchUrls": ["https://www.naukri.com/it-jobs"],
#     "maxItems": 30,
#     "proxyConfiguration": { "useApifyProxy": False },
# }

# # Run the Actor and wait for it to finish
#     run = client.actor("wsrn5gy5C4EDeYCcD").call(run_input=run_input)
#     jobs = list(apify_client.dataset(run["defaultDatasetId"]).iterate_items())
#     return jobs
# =================================================================================================================

# from apify_client import ApifyClient
# import os
# from dotenv import load_dotenv

# load_dotenv()

# # apify_client is correctly initialized here and uses the APIFY_API_TOKEN
# apify_client = ApifyClient(os.getenv("APIFY_API_TOKEN"))

# # Fetch LinkedIn jobs based on search query and location

# def fetch_linkedin_jobs(search_query, location = "india", rows=60):
#     run_input = {
#             "title": search_query,
#             "location": location,
#             "rows": rows,
#             "proxy": {
#                 "useApifyProxy": True,
#                 "apifyProxyGroups": ["RESIDENTIAL"],
#             }
#         }
#     run = apify_client.actor("BHzefUZlZRKWxkTck").call(run_input=run_input)
#     jobs = list(apify_client.dataset(run["defaultDatasetId"]).iterate_items())
#     return jobs


# # Fetch Naukri jobs based on search query and location
# def fetch_naukri_jobs(search_query, location = "india", rows=60):
#     # Construct a better search URL using the keywords
#     search_terms = search_query.replace(",", "-").strip()
    
#     run_input = {
#         # Using the search terms in the URL for better results
#         "searchUrls": [f"https://www.naukri.com/{search_terms}-jobs"],
#         "maxItems": rows,
#         "proxyConfiguration": { "useApifyProxy": False },
#     }

#     # FIX: Changed 'client' to 'apify_client' to use the correctly initialized client object
#     run = apify_client.actor("wsrn5gy5C4EDeYCcD").call(run_input=run_input)
    
#     jobs = list(apify_client.dataset(run["defaultDatasetId"]).iterate_items())
#     return jobs
from apify_client import ApifyClient
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize Apify client with API token from environment variable
apify_client = ApifyClient(os.getenv("APIFY_API_TOKEN"))

def fetch_linkedin_jobs(search_query, location="india", rows=60):
    """
    Fetch LinkedIn jobs via Apify actor.
    
    Args:
        search_query (str): Job title or keywords to search for.
        location (str): Location of the jobs (default: "india").
        rows (int): Number of jobs to fetch (default: 60).
    
    Returns:
        list: List of job items from LinkedIn.
    """
    run_input = {
        "title": search_query,
        "location": location,
        "rows": rows,
        "proxy": {
            "useApifyProxy": True,
            "apifyProxyGroups": ["RESIDENTIAL"],
        }
    }
    run = apify_client.actor("BHzefUZlZRKWxkTck").call(run_input=run_input)
    jobs = list(apify_client.dataset(run["defaultDatasetId"]).iterate_items())
    return jobs

def fetch_naukri_jobs(search_query, location="india", rows=60):
    """
    Fetch Naukri jobs via Apify actor.
    
    Args:
        search_query (str): Job keywords to search for.
        location (str): Location of the jobs (default: "india").
        rows (int): Number of jobs to fetch (default: 60).
    
    Returns:
        list: List of job items from Naukri.
    """
    run_input = {
        "keyword": search_query,
        "maxJobs": rows,
        "freshness": "all",
        "sortBy": "relevance",
        "experience": "all",
    }
    run = apify_client.actor("alpcnRV9YI9lYVPWk").call(run_input=run_input)
    jobs = list(apify_client.dataset(run["defaultDatasetId"]).iterate_items())
    return jobs
