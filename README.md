# Event-Driven Analytics API

A modern, scalable API service that tracks item events (views/purchases) and provides intelligent trending analytics with real-time scoring and insights.

## 🚀 Features

- **Event Tracking**: Record and manage item interactions (views, purchases)
- **Real-time Analytics**: Calculate trending scores with configurable time windows
- **Smart Scoring**: Purchase events = 3 points, View events = 1 point
- **Idempotency**: Prevent duplicate events with idempotency keys
- **Search & Pagination**: Advanced item search with pagination support
- **RESTful API**: Clean, documented REST endpoints
- **Database Design**: Optimized SQLAlchemy models with proper indexing

## 🏗️ Architecture

- **FastAPI**: Modern, fast web framework with automatic API documentation
- **SQLAlchemy**: Robust ORM with relationship modeling
- **Pydantic**: Data validation and serialization
- **Event-Driven**: Built around event streams for scalability
- **Modular Design**: Clean separation of concerns (routes, repositories, schemas)

## 📊 API Endpoints

### Items Management
- `POST /api/items/` - Create new items
- `GET /api/items/` - List items with search & pagination
- `GET /api/items/{id}` - Get specific item
- `PUT /api/items/{id}` - Update item
- `DELETE /api/items/{id}` - Delete item

### Event Tracking
- `POST /api/events/` - Record item events (views/purchases)
- `GET /api/events/trending` - Get trending items with scores

### Health & Monitoring
- `GET /health` - Service health check

## 🛠️ Technology Stack

- **Backend**: Python 3.9+, FastAPI
- **Database**: SQLite (configurable to PostgreSQL/MySQL)
- **ORM**: SQLAlchemy 2.0+
- **Validation**: Pydantic
- **Testing**: pytest with FastAPI TestClient
- **Documentation**: Auto-generated OpenAPI/Swagger

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- pip or poetry

### Installation
```bash
# Clone the repository
git clone https://github.com/yourusername/event-driven-analytics-api.git
cd event-driven-analytics-api

# Create virtual environment
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Running the Application
```bash
# Start the API server
uvicorn app.main:app --reload

# Access the API documentation
# http://127.0.0.1:8000/docs
```

### Running Tests
```bash
# Run all tests
pytest -q

# Run with coverage
pytest --cov=app tests/
```

## 📈 Trending Algorithm

The trending system calculates scores based on recent activity:

- **View Event**: +1 point
- **Purchase Event**: +3 points
- **Time Window**: Configurable (default: 24 hours)
- **Ranking**: By score (descending), then by recency

## 🔧 Configuration

Environment variables (optional):
```bash
DATABASE_URL=sqlite:///./app.db
```

## 🧪 Testing

The project includes comprehensive tests covering:
- Item CRUD operations
- Event recording and idempotency
- Trending calculations
- Search and pagination
- Error handling

## 🚧 Future Enhancements

- [ ] Real-time WebSocket updates
- [ ] Machine learning trend predictions
- [ ] User behavior analytics
- [ ] Advanced event filtering
- [ ] Performance metrics and monitoring
- [ ] Docker containerization
- [ ] CI/CD pipeline

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🎯 Use Cases

- **E-commerce**: Track product popularity and trends
- **Content Platforms**: Monitor article/video engagement
- **Social Media**: Analyze post performance over time
- **Analytics Dashboards**: Real-time data visualization
- **Recommendation Systems**: Data source for ML models

---

Built with ❤️ using FastAPI and modern Python practices.