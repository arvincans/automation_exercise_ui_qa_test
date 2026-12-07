URL_PROD = "https://www.automationexercise.com/"

DEFAULT_TIMEOUT = 15000
ADS_TIMEOUT = 2000
HEADLESS = False
SLOW_MO = 300

# Retry saat website menampilkan "This website is under heavy load (queue full)"
HEAVY_LOAD_MAX_RETRIES = 5
HEAVY_LOAD_RETRY_DELAY = 3  # detik

# Auto-rerun test jika gagal (mis. karena server overload di tengah skenario)
TEST_MAX_RERUNS = 2
TEST_RERUN_DELAY = 3  # detik
