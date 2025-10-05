import axios from 'axios';

const API_BASE_URL = '/api/tradingeconomics';

// Helper function to handle API requests
const makeRequest = async (endpoint, params = {}) => {
  try {
    const response = await axios.get(`${API_BASE_URL}${endpoint}`, { params });
    return response.data;
  } catch (error) {
    console.error(`Error fetching ${endpoint}:`, error);
    throw error;
  }
};

// News endpoints
export const getNews = async (country = null, category = null, limit = 50) => {
  const params = {};
  if (country) params.country = country;
  if (category) params.category = category;
  if (limit) params.limit = limit;
  
  return makeRequest('/news', params);
};

export const getArticleById = async (articleId) => {
  return makeRequest(`/news/${articleId}`);
};

// Calendar endpoints
export const getEconomicCalendar = async (countries = [], importance = null, startDate = null, endDate = null) => {
  const params = {};
  if (countries && countries.length > 0) params.country = countries.join(',');
  if (importance) params.importance = importance;
  if (startDate) params.startDate = startDate;
  if (endDate) params.endDate = endDate;
  
  return makeRequest('/calendar', params);
};

// Indicators endpoints
export const getEconomicIndicators = async (country = 'all', indicator = null, startDate = null, endDate = null) => {
  const params = { country };
  if (indicator) params.indicator = indicator;
  if (startDate) params.startDate = startDate;
  if (endDate) params.endDate = endDate;
  
  return makeRequest('/indicators', params);
};

// Markets endpoints
export const getMarkets = async (symbol = null, country = null) => {
  const params = {};
  if (symbol) params.symbol = symbol;
  if (country) params.country = country;
  
  return makeRequest('/markets', params);
};

// Search endpoint
export const search = async (query, type = 'news') => {
  return makeRequest('/search', { q: query, type });
};

// Get available countries
export const getAvailableCountries = async () => {
  return makeRequest('/countries');
};

// Get available indicators
export const getAvailableIndicators = async () => {
  return makeRequest('/indicators/list');
};

// Get importance levels
export const getImportanceLevels = () => {
  return [
    { value: 1, label: 'Low' },
    { value: 2, label: 'Medium' },
    { value: 3, label: 'High' }
  ];
};

// Default export with all methods
export default {
  getNews,
  getArticleById,
  getEconomicCalendar,
  getEconomicIndicators,
  getMarkets,
  search,
  getAvailableCountries,
  getAvailableIndicators,
  getImportanceLevels
};
