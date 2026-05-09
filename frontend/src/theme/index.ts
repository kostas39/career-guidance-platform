import { createTheme } from '@mui/material/styles'

const theme = createTheme({
  palette: {
    mode: 'light',
    primary: {
      main: '#6366F1',
      light: '#818CF8',
      dark: '#4338CA',
      contrastText: '#ffffff',
    },
    secondary: {
      main: '#A855F7',
      light: '#C084FC',
      dark: '#7E22CE',
      contrastText: '#ffffff',
    },
    success: {
      main: '#22C55E',
      light: '#4ADE80',
      dark: '#15803D',
    },
    warning: {
      main: '#F59E0B',
    },
    error: {
      main: '#EF4444',
    },
    background: {
      default: '#FAFAFA',
      paper: '#FFFFFF',
    },
    text: {
      primary: '#09090B',
      secondary: '#71717A',
    },
    divider: '#E4E4E7',
    grey: {
      50:  '#FAFAFA',
      100: '#F4F4F5',
      200: '#E4E4E7',
      300: '#D4D4D8',
      400: '#A1A1AA',
      500: '#71717A',
      600: '#52525B',
      700: '#3F3F46',
      800: '#27272A',
      900: '#18181B',
    },
  },
  typography: {
    fontFamily: '"Inter", system-ui, -apple-system, sans-serif',
    h1: { fontWeight: 800, letterSpacing: '-0.04em', lineHeight: 1.05 },
    h2: { fontWeight: 800, letterSpacing: '-0.03em', lineHeight: 1.1 },
    h3: { fontWeight: 700, letterSpacing: '-0.025em', lineHeight: 1.2 },
    h4: { fontWeight: 700, letterSpacing: '-0.02em' },
    h5: { fontWeight: 600, letterSpacing: '-0.01em' },
    h6: { fontWeight: 600 },
    button: { fontWeight: 600, textTransform: 'none', letterSpacing: '-0.01em' },
    body1: { lineHeight: 1.7 },
    body2: { lineHeight: 1.6 },
  },
  shape: { borderRadius: 10 },
  shadows: [
    'none',
    '0 1px 2px rgba(0,0,0,0.05)',
    '0 1px 3px rgba(0,0,0,0.07), 0 1px 2px rgba(0,0,0,0.04)',
    '0 4px 6px rgba(0,0,0,0.05), 0 2px 4px rgba(0,0,0,0.04)',
    '0 10px 15px rgba(0,0,0,0.05), 0 4px 6px rgba(0,0,0,0.03)',
    '0 20px 25px rgba(0,0,0,0.06), 0 8px 10px rgba(0,0,0,0.03)',
    '0 25px 50px rgba(0,0,0,0.08)',
    '0 25px 50px rgba(0,0,0,0.10)',
    '0 25px 50px rgba(0,0,0,0.12)',
    '0 25px 50px rgba(0,0,0,0.14)',
    '0 25px 50px rgba(0,0,0,0.16)',
    '0 25px 50px rgba(0,0,0,0.18)',
    '0 25px 50px rgba(0,0,0,0.20)',
    '0 25px 50px rgba(0,0,0,0.22)',
    '0 25px 50px rgba(0,0,0,0.24)',
    '0 25px 50px rgba(0,0,0,0.26)',
    '0 25px 50px rgba(0,0,0,0.28)',
    '0 25px 50px rgba(0,0,0,0.30)',
    '0 25px 50px rgba(0,0,0,0.32)',
    '0 25px 50px rgba(0,0,0,0.34)',
    '0 25px 50px rgba(0,0,0,0.36)',
    '0 25px 50px rgba(0,0,0,0.38)',
    '0 25px 50px rgba(0,0,0,0.40)',
    '0 25px 50px rgba(0,0,0,0.42)',
    '0 35px 60px rgba(0,0,0,0.50)',
  ],
  components: {
    MuiButton: {
      styleOverrides: {
        root: {
          borderRadius: 8,
          padding: '10px 20px',
          fontSize: '0.9rem',
          fontWeight: 600,
          boxShadow: 'none',
          '&:hover': { boxShadow: 'none' },
        },
        sizeLarge: { padding: '13px 28px', fontSize: '0.95rem' },
        sizeSmall: { padding: '6px 14px', fontSize: '0.8rem' },
        containedPrimary: {
          background: 'linear-gradient(135deg, #6366F1 0%, #8B5CF6 100%)',
          '&:hover': { background: 'linear-gradient(135deg, #4F46E5 0%, #7C3AED 100%)' },
        },
      },
    },
    MuiCard: {
      styleOverrides: {
        root: {
          borderRadius: 14,
          border: '1px solid #E4E4E7',
          boxShadow: '0 1px 3px rgba(0,0,0,0.06)',
          transition: 'all 0.2s ease',
        },
      },
    },
    MuiPaper: {
      styleOverrides: {
        root: { borderRadius: 14 },
        elevation1: { boxShadow: '0 1px 3px rgba(0,0,0,0.07), 0 1px 2px rgba(0,0,0,0.04)' },
      },
    },
    MuiChip: {
      styleOverrides: {
        root: { fontWeight: 500, borderRadius: 6 },
      },
    },
    MuiTextField: {
      styleOverrides: {
        root: {
          '& .MuiOutlinedInput-root': {
            borderRadius: 8,
            backgroundColor: '#FAFAFA',
            '&.Mui-focused': { backgroundColor: '#fff' },
            '&:hover .MuiOutlinedInput-notchedOutline': { borderColor: '#6366F1' },
            '&.Mui-focused .MuiOutlinedInput-notchedOutline': { borderColor: '#6366F1' },
          },
        },
      },
    },
    MuiLinearProgress: {
      styleOverrides: {
        root: { borderRadius: 4, backgroundColor: '#F4F4F5' },
        bar: { borderRadius: 4 },
      },
    },
    MuiDivider: {
      styleOverrides: { root: { borderColor: '#E4E4E7' } },
    },
  },
})

export default theme
