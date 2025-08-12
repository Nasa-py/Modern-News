# 🌐 Modern News App

A sleek, modern Android-inspired news application built with PyQt5 that fetches and displays news articles in beautiful, interactive cards. Search for any topic and get the latest news with a contemporary user interface.

![Python](https://img.shields.io/badge/python-v3.7+-blue.svg)
![PyQt5](https://img.shields.io/badge/PyQt5-GUI-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## ✨ Features

### 🎨 **Modern Android-Inspired Design**
- Material Design aesthetics with card-based layout
- Smooth animations and hover effects
- Gradient headers and rounded corners
- Contemporary color scheme and typography
- Custom styled scrollbars and progress indicators

### 🔍 **Powerful Search Capabilities**
- Search for any news topic, trend, or event
- Real-time news fetching with threaded API calls
- No UI freezing during data loading
- Intelligent error handling with user-friendly messages

### 📰 **Interactive News Cards**
- Elegant cards with shadows and hover animations
- Article titles, descriptions, sources, and publish dates
- Direct links to full articles
- Responsive design that adapts to different screen sizes

### ⚡ **Performance Optimized**
- Background threading for API calls
- Smooth UI interactions
- Efficient memory management
- Fast loading and responsive interface

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### 1. Clone or Download
Download the source code and navigate to the project directory.

### 2. Install Dependencies
```bash
pip install PyQt5 requests python-dotenv
```

### 3. Get Your API Key
1. Visit [NewsAPI.org](https://newsapi.org/)
2. Sign up for a free account
3. Get your API key from the dashboard

### 4. Setup Environment Variables
Create a `.env` file in the project directory:
```env
API_Key=your_newsapi_key_here
```

### 5. Run the Application
```bash
python news_app.py
```

## 📱 Usage

### Getting Started
1. **Launch the App**: Run `python news_app.py`
2. **Search**: Enter any topic in the search box (e.g., "technology", "sports", "bitcoin")
3. **Browse**: Scroll through the beautiful news cards
4. **Read More**: Click "READ ARTICLE" to open the full story in your browser

### Search Examples
- **General Topics**: "technology", "science", "politics"
- **Companies**: "Apple", "Tesla", "Microsoft"
- **Events**: "Olympics", "elections", "climate change"
- **Trends**: "AI", "cryptocurrency", "space exploration"
- **Locations**: "Japan earthquake", "California wildfire"

## 🏗️ Project Structure

```
modern-news-app/
│
├── news_app.py          # Main application file
├── .env                 # Environment variables (create this)
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## 🛠️ Technical Details

### Architecture
- **Main Window**: `ModernNewsApp` - Handles UI and user interactions
- **News Cards**: `NewsCard` - Individual article display components
- **Background Worker**: `NewsWorker` - Threaded API communication
- **API Integration**: NewsAPI.org for fetching articles

### Key Technologies
- **PyQt5**: Modern GUI framework
- **Requests**: HTTP library for API calls
- **Python-dotenv**: Environment variable management
- **Threading**: Non-blocking API operations

### UI Components
- Gradient header with app branding
- Rounded search input with focus effects
- Progress bar for loading states
- Scrollable news feed with custom styling
- Interactive cards with hover animations

## 🎨 Customization

### Styling
The app uses a modern color palette that can be customized in the CSS-like stylesheets within the code:

- **Primary Blue**: `#007bff`
- **Background**: `#f8f9fa`
- **Card Background**: `#ffffff`
- **Text Colors**: Various shades of gray for hierarchy

### API Configuration
Currently configured for NewsAPI, but can be easily adapted for other news APIs by modifying the `NewsWorker` class.

## 🔧 Requirements

### System Requirements
- **Operating System**: Windows, macOS, or Linux
- **Python**: 3.7+
- **Memory**: 100MB+ RAM
- **Network**: Internet connection for API calls

### Python Dependencies
```
PyQt5>=5.15.0
requests>=2.25.0
python-dotenv>=0.19.0
```

## 📊 API Information

### NewsAPI.org
- **Free Tier**: 1,000 requests per day
- **Rate Limit**: No specific rate limit mentioned
- **Language Support**: Multiple languages (app uses English)
- **Data Coverage**: Worldwide news sources

### Response Format
The app handles NewsAPI's JSON response format:
```json
{
  "status": "ok",
  "totalResults": 1000,
  "articles": [
    {
      "title": "Article Title",
      "description": "Article description...",
      "url": "https://example.com/article",
      "source": {"name": "Source Name"},
      "publishedAt": "2024-01-15T10:30:00Z"
    }
  ]
}
```

## 🚨 Troubleshooting

### Common Issues

**1. API Key Errors**
- Ensure your `.env` file exists and contains the correct API key
- Verify your NewsAPI key is active and not expired
- Check for any typos in the environment variable name

**2. Network Connection Issues**
- Verify internet connectivity
- Check if your firewall is blocking the application
- Try searching for different topics

**3. No Results Found**
- Try different search terms
- Check if the topic has recent news coverage
- Verify your API key has remaining quota

**4. UI Not Loading Properly**
- Ensure all dependencies are installed correctly
- Try running with `python -m pip install --upgrade PyQt5`
- Check Python version compatibility

## 🤝 Contributing

Contributions are welcome! Here are some ways you can help:

### Feature Ideas
- Add more news sources/APIs
- Implement article bookmarking
- Add category filters
- Create dark/light theme toggle
- Add article sharing functionality

### Bug Reports
When reporting bugs, please include:
- Python version
- Operating system
- Error messages
- Steps to reproduce

### Code Style
- Follow PEP 8 guidelines
- Add docstrings to new functions
- Maintain the existing code structure
- Test changes thoroughly

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **NewsAPI.org** for providing the news data
- **PyQt5 Community** for the excellent GUI framework
- **Material Design** for design inspiration
- **Open Source Community** for tools and libraries

## 📞 Support

If you encounter any issues or have questions:

1. **Check the Troubleshooting section** above
2. **Review the API documentation** at NewsAPI.org
3. **Create an issue** with detailed information
4. **Check existing issues** for similar problems

## 🔮 Future Enhancements

### Planned Features
- [ ] Multiple news source support
- [ ] Article categories and filtering
- [ ] Offline reading capability
- [ ] Article bookmarking system
- [ ] Dark theme support
- [ ] Push notifications for breaking news
- [ ] Article sharing functionality
- [ ] Search history
- [ ] Custom news feeds

### Technical Improvements
- [ ] Database integration for caching
- [ ] Image loading and caching
- [ ] Better error handling
- [ ] Unit tests implementation
- [ ] Performance optimizations
- [ ] Cross-platform packaging

---

**Made with ❤️ using Python and PyQt5**

*Stay informed, stay connected!* 📰