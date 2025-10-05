import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './MarketNews.css';

const MarketNews = () => {
  const [news, setNews] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [category, setCategory] = useState('business');
  const [page, setPage] = useState(1);
  const pageSize = 6;

  const categories = [
    { value: 'business', label: 'Business' },
    { value: 'technology', label: 'Technology' },
    { value: 'general', label: 'General' },
    { value: 'health', label: 'Health' },
    { value: 'science', label: 'Science' },
    { value: 'sports', label: 'Sports' },
    { value: 'entertainment', label: 'Entertainment' },
  ];

  useEffect(() => {
    const fetchNews = async () => {
      try {
        setLoading(true);
        const response = await axios.get('/api/market-news/', {
          params: {
            category,
            page,
            page_size: pageSize
          }
        });
        setNews(response.data);
        setError(null);
      } catch (err) {
        console.error('Error fetching news:', err);
        setError('Failed to load market news. Please try again later.');
      } finally {
        setLoading(false);
      }
    };

    fetchNews();
  }, [category, page]);

  const handleCategoryChange = (e) => {
    setCategory(e.target.value);
    setPage(1); // Reset to first page when changing category
  };

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  return (
    <div className="market-news">
      <div className="news-header">
        <h2>Market News</h2>
        <div className="news-controls">
          <select 
            value={category} 
            onChange={handleCategoryChange}
            className="category-select"
          >
            {categories.map(cat => (
              <option key={cat.value} value={cat.value}>
                {cat.label}
              </option>
            ))}
          </select>
          <div className="pagination">
            <button 
              onClick={() => setPage(p => Math.max(1, p - 1))}
              disabled={page === 1}
            >
              &lt;
            </button>
            <span>Page {page}</span>
            <button 
              onClick={() => setPage(p => p + 1)}
              disabled={news.length < pageSize}
            >
              &gt;
            </button>
          </div>
        </div>
      </div>

      {loading ? (
        <div className="loading">Loading news...</div>
      ) : error ? (
        <div className="error">{error}</div>
      ) : (
        <div className="news-grid">
          {news.map((article, index) => (
            <a 
              key={index} 
              href={article.url} 
              target="_blank" 
              rel="noopener noreferrer"
              className="news-card"
            >
              {article.image_url && (
                <div className="news-image">
                  <img src={article.image_url} alt={article.title} />
                </div>
              )}
              <div className="news-content">
                <h3>{article.title}</h3>
                {article.description && <p>{article.description}</p>}
                <div className="news-meta">
                  <span className="source">{article.source}</span>
                  <span className="date">{formatDate(article.published_at)}</span>
                </div>
              </div>
            </a>
          ))}
        </div>
      )}
    </div>
  );
};

export default MarketNews;
