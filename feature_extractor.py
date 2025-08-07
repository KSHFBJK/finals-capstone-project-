import re
import urllib.parse

def extract_features_from_url(url):
    features = []

    # Length of URL
    features.append(len(url))

    # Count of dots
    features.append(url.count('.'))

    # Presence of '@'
    features.append(1 if '@' in url else 0)

    # Presence of '-'
    features.append(1 if '-' in url else 0)

    # Presence of 'https'
    features.append(1 if 'https' in url else 0)

    # Count of subdomains
    hostname = urllib.parse.urlparse(url).hostname
    features.append(len(hostname.split('.')) if hostname else 0)

    return [features]
