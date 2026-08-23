# LinkedIn Lead Generator - Python Web Scraper

## 🚀 Overview

Extract B2B leads and contact information from LinkedIn searches and profiles.


## 🔑 Keywords

- linkedin scraper
- lead generation
- b2b leads
- sales prospecting

## 🔧 Configuration

1. Get your API key from [ScraperAPI](https://scraperapi.enricho.io)
2. Copy `.env.example` to `.env`
3. Add your `SCRAPERAPI_KEY` to the `.env` file

## ✨ Features

- Extract lead data from linkedin
- Automated proxy rotation and CAPTCHA handling
- Export data to JSON/CSV formats
- Configurable rate limiting and retry logic
- Async/await with aiohttp

## 🛠️ Tech Stack

- Python 3.8+
- ScraperAPI for proxy management
- requests, beautifulsoup4
- python-dotenv

## 📦 Installation

```bash
# Clone the repository
git clone
cd linkedin-lead-generator-python

# Install dependencies
pip install -r requirements.txt
```

### Advanced Configuration

```python

scraper = Scraper(
    timeout=30000,
    retries=3,
    country='US',
    render=True,
    premium=False
)

```

## 🤝 Contributing

Contributions are welcome! Please read the contributing guidelines before submitting a PR.

## 📄 License

MIT License - see the [LICENSE](LICENSE) file for details

## 🔗 Resources

- [ScraperAPI Documentation](https://scraperapi.enricho.io)
- [linkedin Website](https://linkedin.com)

## ⭐ Support

If this project helps you, please consider giving it a star!

---
Built with ❤️ using [ScraperAPI](https://scraperapi.enricho.io)