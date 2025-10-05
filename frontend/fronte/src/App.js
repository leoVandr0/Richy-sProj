import React from 'react';
import { ThemeProvider, createTheme } from '@mui/material/styles';
import CssBaseline from '@mui/material/CssBaseline';
import { LocalizationProvider } from '@mui/x-date-pickers';
import { AdapterDateFns } from '@mui/x-date-pickers/AdapterDateFns';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import { AppBar, Toolbar, Typography, Container, Box, Button } from '@mui/material';
import './App.css';
import EconomicCalendar from './components/EconomicCalendar/EconomicCalendar';
import CurrencyStrengthMeter from './components/CurrencyStrengthMeter/CurrencyStrengthMeter';
import TradingEconomicsDashboard from './components/TradingEconomics';

// Create a theme instance
const theme = createTheme({
  palette: {
    primary: {
      main: '#1976d2',
    },
    secondary: {
      main: '#dc004e',
    },
    background: {
      default: '#f5f5f5',
    },
  },
  typography: {
    fontFamily: '"Roboto", "Helvetica", "Arial", sans-serif',
    h1: {
      fontSize: '2.5rem',
      fontWeight: 500,
    },
    h2: {
      fontSize: '1.8rem',
      fontWeight: 500,
      marginBottom: '1rem',
    },
  },
  components: {
    MuiButton: {
      styleOverrides: {
        root: {
          textTransform: 'none',
          margin: '0 4px',
        },
      },
    },
  },
});

function App() {
  return (
    <ThemeProvider theme={theme}>
      <LocalizationProvider dateAdapter={AdapterDateFns}>
        <CssBaseline />
        <Router>
          <Box sx={{ display: 'flex', flexDirection: 'column', minHeight: '100vh' }}>
            <AppBar position="static" color="primary">
              <Toolbar>
                <Typography variant="h6" component="div" sx={{ flexGrow: 1 }}>
                  Forex Dashboard
                </Typography>
                <Box>
                  <Button color="inherit" component={Link} to="/">Home</Button>
                  <Button color="inherit" component={Link} to="/trading-economics">Trading Economics</Button>
                </Box>
              </Toolbar>
            </AppBar>
            
            <Container maxWidth="xl" sx={{ flexGrow: 1, py: 4 }}>
              <Routes>
                <Route path="/trading-economics" element={<TradingEconomicsDashboard />} />
                <Route path="/" element={
                  <>
                    <Box sx={{ mb: 4 }}>
                      <h2>Economic Calendar</h2>
                      <EconomicCalendar />
                    </Box>
                    <Box sx={{ mb: 4 }}>
                      <h2>Currency Strength Meter</h2>
                      <CurrencyStrengthMeter />
                    </Box>
                  </>
                } />
              </Routes>
            </Container>
            
            <Box component="footer" sx={{ py: 3, px: 2, mt: 'auto', backgroundColor: (theme) => theme.palette.grey[200] }}>
              <Container maxWidth="xl">
                <Typography variant="body2" color="text.secondary" align="center">
                  © {new Date().getFullYear()} Forex Dashboard. All rights reserved.
                </Typography>
              </Container>
            </Box>
          </Box>
        </Router>
      </LocalizationProvider>
    </ThemeProvider>
  );
}

export default App;
