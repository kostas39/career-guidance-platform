import React, { useState, useEffect } from 'react'
import {
  BrowserRouter as Router,
  Routes,
  Route,
  Navigate,
  useNavigate,
  useLocation,
} from 'react-router-dom'
import {
  AppBar,
  Box,
  Button,
  Container,
  Drawer,
  IconButton,
  List,
  ListItem,
  ListItemButton,
  ListItemText,
  Toolbar,
  Typography,
  useMediaQuery,
  useTheme,
} from '@mui/material'
import MenuIcon from '@mui/icons-material/Menu'
import AutoAwesomeIcon from '@mui/icons-material/AutoAwesome'
import Home from './pages/Home'
import Assessment from './pages/Assessment'
import Recommendations from './pages/Recommendations'
import CareerDetails from './pages/CareerDetails'

const DARK_PATHS = ['/', '']   // pages with a dark hero where nav starts transparent

function NavBar() {
  const navigate = useNavigate()
  const location = useLocation()
  const theme = useTheme()
  const isMobile = useMediaQuery(theme.breakpoints.down('md'))
  const [scrolled, setScrolled] = useState(false)
  const [drawerOpen, setDrawerOpen] = useState(false)

  const isDarkPage = DARK_PATHS.includes(location.pathname)

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 60)
    window.addEventListener('scroll', onScroll, { passive: true })
    return () => window.removeEventListener('scroll', onScroll)
  }, [])

  // Reset scroll state on route change
  useEffect(() => { setScrolled(false) }, [location.pathname])

  const transparent = isDarkPage && !scrolled
  const darkMode    = isDarkPage  // text colour in hero area

  const navLinks = [
    { label: 'Home', path: '/' },
  ]

  return (
    <AppBar
      position="fixed"
      elevation={0}
      sx={{
        bgcolor: transparent ? 'transparent' : 'rgba(255,255,255,0.95)',
        backdropFilter: transparent ? 'none' : 'blur(14px)',
        borderBottom: transparent ? 'none' : '1px solid #E4E4E7',
        transition: 'all 0.25s ease',
        color: darkMode && !scrolled ? '#FAFAFA' : 'text.primary',
      }}
    >
      <Toolbar sx={{ py: 1 }}>
        {/* Logo */}
        <Box
          onClick={() => navigate('/')}
          sx={{ display: 'flex', alignItems: 'center', gap: 1.25, cursor: 'pointer', flexGrow: 1, userSelect: 'none' }}
        >
          <Box
            sx={{
              width: 32, height: 32, borderRadius: 1.5,
              background: 'linear-gradient(135deg, #6366F1, #A855F7)',
              display: 'flex', alignItems: 'center', justifyContent: 'center',
            }}
          >
            <AutoAwesomeIcon sx={{ color: 'white', fontSize: 17 }} />
          </Box>
          <Typography
            variant="subtitle1"
            fontWeight={700}
            sx={{ color: darkMode && !scrolled ? '#FAFAFA' : '#09090B', letterSpacing: '-0.02em' }}
          >
            CareerAI
          </Typography>
        </Box>

        {isMobile ? (
          <>
            <IconButton onClick={() => setDrawerOpen(true)} sx={{ color: darkMode && !scrolled ? '#FAFAFA' : 'text.primary' }}>
              <MenuIcon />
            </IconButton>
            <Drawer anchor="right" open={drawerOpen} onClose={() => setDrawerOpen(false)}
              PaperProps={{ sx: { width: 260, bgcolor: '#09090B', border: 'none' } }}>
              <Box sx={{ p: 3 }}>
                <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 4 }}>
                  <Box sx={{ width: 28, height: 28, borderRadius: 1, background: 'linear-gradient(135deg, #6366F1, #A855F7)', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                    <AutoAwesomeIcon sx={{ color: 'white', fontSize: 15 }} />
                  </Box>
                  <Typography fontWeight={700} sx={{ color: '#FAFAFA' }}>CareerAI</Typography>
                </Box>
                <List disablePadding>
                  {navLinks.map((l) => (
                    <ListItem key={l.path} disablePadding sx={{ mb: 0.5 }}>
                      <ListItemButton
                        onClick={() => { navigate(l.path); setDrawerOpen(false) }}
                        sx={{ borderRadius: 2, py: 1.25, '&:hover': { bgcolor: '#18181B' }, '&.Mui-selected': { bgcolor: '#6366F120' } }}
                        selected={location.pathname === l.path}
                      >
                        <ListItemText primary={l.label} primaryTypographyProps={{ sx: { color: '#A1A1AA', fontWeight: 500 } }} />
                      </ListItemButton>
                    </ListItem>
                  ))}
                </List>
                <Button fullWidth variant="contained" sx={{ mt: 3 }}
                  onClick={() => { navigate('/assessment'); setDrawerOpen(false) }}>
                  Start Assessment
                </Button>
              </Box>
            </Drawer>
          </>
        ) : (
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 0.5 }}>
            {navLinks.map((l) => (
              <Button
                key={l.path}
                onClick={() => navigate(l.path)}
                sx={{
                  color: darkMode && !scrolled
                    ? location.pathname === l.path ? '#FAFAFA' : '#71717A'
                    : location.pathname === l.path ? '#09090B' : '#71717A',
                  fontWeight: location.pathname === l.path ? 700 : 500,
                  px: 1.5,
                  borderRadius: 2,
                  '&:hover': { color: darkMode && !scrolled ? '#FAFAFA' : '#09090B', bgcolor: darkMode && !scrolled ? '#18181B' : '#F4F4F5' },
                }}
              >
                {l.label}
              </Button>
            ))}
            <Button
              variant="contained"
              onClick={() => navigate('/assessment')}
              sx={{ ml: 2 }}
            >
              Start Assessment
            </Button>
          </Box>
        )}
      </Toolbar>
    </AppBar>
  )
}

function Footer() {
  return (
    <Box sx={{ bgcolor: '#09090B', py: 6, borderTop: '1px solid #18181B' }}>
      <Container maxWidth="lg">
        <Box sx={{ display: 'flex', flexDirection: { xs: 'column', md: 'row' }, justifyContent: 'space-between', alignItems: { md: 'center' }, gap: 3 }}>
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 1.25 }}>
            <Box sx={{ width: 28, height: 28, borderRadius: 1.5, background: 'linear-gradient(135deg, #6366F1, #A855F7)', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
              <AutoAwesomeIcon sx={{ color: 'white', fontSize: 15 }} />
            </Box>
            <Typography fontWeight={700} sx={{ color: '#FAFAFA', letterSpacing: '-0.02em' }}>CareerAI</Typography>
          </Box>
          <Typography variant="caption" sx={{ color: '#3F3F46', textAlign: { xs: 'left', md: 'right' } }}>
            AI-Powered Career Guidance Platform &nbsp;·&nbsp; University of West London &nbsp;·&nbsp; Final Year Project 2026
          </Typography>
        </Box>
      </Container>
    </Box>
  )
}

export default function App() {
  return (
    <Router>
      <Box sx={{ display: 'flex', flexDirection: 'column', minHeight: '100vh', bgcolor: 'background.default' }}>
        <NavBar />
        <Box component="main" sx={{ flex: 1 }}>
          <Routes>
            <Route path="/"            element={<Home />} />
            <Route path="/assessment"  element={<Assessment />} />
            <Route path="/recommendations" element={<Recommendations />} />
            <Route path="/career/:careerId" element={<CareerDetails />} />
            <Route path="*"            element={<Navigate to="/" replace />} />
          </Routes>
        </Box>
        <Footer />
      </Box>
    </Router>
  )
}
