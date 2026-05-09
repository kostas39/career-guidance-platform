import React, { useState, useEffect } from 'react'
import { useNavigate, useLocation } from 'react-router-dom'
import {
  Alert,
  Box,
  Button,
  Chip,
  CircularProgress,
  Container,
  FormControl,
  Grid,
  InputLabel,
  LinearProgress,
  MenuItem,
  Select,
  Typography,
} from '@mui/material'
import ArrowForwardIcon from '@mui/icons-material/ArrowForward'
import ArrowBackIcon from '@mui/icons-material/ArrowBack'
import TrendingUpIcon from '@mui/icons-material/TrendingUp'
import AttachMoneyIcon from '@mui/icons-material/AttachMoney'
import TuneIcon from '@mui/icons-material/Tune'
import { getRecommendations } from '../api/client'
import { CareerRecommendation, UserProfile } from '../types'

type Sort = 'score' | 'salary' | 'growth'

function ScoreBadge({ score }: { score: number }) {
  const pct = Math.round(score * 100)
  const color = pct >= 70 ? '#22C55E' : pct >= 45 ? '#6366F1' : '#F59E0B'
  const bg    = pct >= 70 ? '#22C55E15' : pct >= 45 ? '#6366F115' : '#F59E0B15'
  return (
    <Box sx={{ px: 1.75, py: 0.75, borderRadius: 2, bgcolor: bg, border: `1px solid ${color}30`, flexShrink: 0 }}>
      <Typography sx={{ color, fontWeight: 800, fontSize: '0.9rem', lineHeight: 1 }}>
        {pct}%
      </Typography>
    </Box>
  )
}

function CareerRow({ career, rank, onClick }: { career: CareerRecommendation; rank: number; onClick: () => void }) {
  const pct = Math.round(career.match_score * 100)
  const isTop = rank === 0

  return (
    <Box
      onClick={onClick}
      sx={{
        display: 'flex',
        gap: 3,
        p: 3,
        borderRadius: 3,
        border: '1px solid',
        borderColor: isTop ? '#6366F130' : '#E4E4E7',
        bgcolor: isTop ? '#6366F105' : '#fff',
        cursor: 'pointer',
        transition: 'all 0.15s',
        '&:hover': { borderColor: '#6366F1', transform: 'translateX(4px)', boxShadow: '0 4px 20px rgba(99,102,241,0.08)' },
        alignItems: 'flex-start',
      }}
    >
      {/* rank */}
      <Typography
        sx={{
          fontSize: '1.1rem', fontWeight: 800, color: isTop ? '#6366F1' : '#D4D4D8',
          letterSpacing: '-0.03em', lineHeight: 1, minWidth: 28, pt: 0.25,
        }}
      >
        {String(rank + 1).padStart(2, '0')}
      </Typography>

      {/* body */}
      <Box sx={{ flex: 1, minWidth: 0 }}>
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1.5, mb: 0.75, flexWrap: 'wrap' }}>
          <Typography variant="subtitle1" fontWeight={700} sx={{ color: '#09090B' }}>
            {career.title}
          </Typography>
          {isTop && (
            <Box sx={{ px: 1.25, py: 0.35, borderRadius: 99, bgcolor: '#6366F1', }}>
              <Typography sx={{ color: '#fff', fontSize: '0.65rem', fontWeight: 700, letterSpacing: 0.5, textTransform: 'uppercase' }}>
                Top match
              </Typography>
            </Box>
          )}
        </Box>

        <Typography variant="body2" sx={{ color: '#71717A', mb: 1.75, lineHeight: 1.5 }}>
          {career.description}
        </Typography>

        {/* match bar */}
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 2, mb: 1.75 }}>
          <Box sx={{ flex: 1 }}>
            <LinearProgress
              variant="determinate"
              value={pct}
              sx={{
                height: 5,
                '& .MuiLinearProgress-bar': {
                  background: pct >= 70 ? 'linear-gradient(90deg,#22C55E,#16A34A)' : pct >= 45 ? 'linear-gradient(90deg,#6366F1,#8B5CF6)' : 'linear-gradient(90deg,#F59E0B,#D97706)',
                },
              }}
            />
          </Box>
          <Typography variant="caption" sx={{ color: '#A1A1AA', fontWeight: 600, fontSize: '0.75rem', flexShrink: 0 }}>
            {pct}% match
          </Typography>
        </Box>

        {/* chips row */}
        <Box sx={{ display: 'flex', gap: 1, flexWrap: 'wrap', alignItems: 'center' }}>
          {career.matching_skills.slice(0, 4).map((sk) => (
            <Chip key={sk} label={sk} size="small"
              sx={{ bgcolor: '#F4F4F5', color: '#52525B', fontWeight: 500, fontSize: '0.72rem', height: 24, borderRadius: '6px' }} />
          ))}
          {career.matching_skills.length > 4 && (
            <Typography variant="caption" sx={{ color: '#A1A1AA', fontSize: '0.72rem' }}>
              +{career.matching_skills.length - 4} more matched
            </Typography>
          )}
        </Box>
      </Box>

      {/* right meta */}
      <Box sx={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-end', gap: 1.5, flexShrink: 0, pl: 1 }}>
        <ScoreBadge score={career.match_score} />
        {career.average_salary && (
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 0.5 }}>
            <AttachMoneyIcon sx={{ fontSize: 13, color: '#22C55E' }} />
            <Typography variant="caption" sx={{ color: '#52525B', fontWeight: 600, fontSize: '0.78rem', whiteSpace: 'nowrap' }}>
              {career.average_salary}
            </Typography>
          </Box>
        )}
        {career.growth_rate && (
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 0.5 }}>
            <TrendingUpIcon sx={{ fontSize: 13, color: '#6366F1' }} />
            <Typography variant="caption" sx={{ color: '#52525B', fontWeight: 600, fontSize: '0.78rem', whiteSpace: 'nowrap' }}>
              {career.growth_rate}
            </Typography>
          </Box>
        )}
        <ArrowForwardIcon sx={{ fontSize: 16, color: '#D4D4D8', mt: 0.5 }} />
      </Box>
    </Box>
  )
}

export default function Recommendations() {
  const navigate = useNavigate()
  const location = useLocation()
  const [recs, setRecs]       = useState<CareerRecommendation[]>([])
  const [profile, setProfile] = useState<UserProfile | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError]     = useState<string | null>(null)
  const [sort, setSort]       = useState<Sort>('score')

  useEffect(() => {
    const run = async () => {
      let p: UserProfile | null = location.state?.userProfile ?? null
      if (!p) { const s = localStorage.getItem('userProfile'); p = s ? JSON.parse(s) : null }
      if (!p) { navigate('/assessment'); return }
      setProfile(p)
      try {
        const data = await getRecommendations({ user_id: p.userId, skills: p.skills, interests: p.interests, top_n: 10 })
        setRecs(data)
      } catch { setError('Could not load recommendations. Please try again.') }
      finally { setLoading(false) }
    }
    run()
  }, [location, navigate])

  const sorted = [...recs].sort((a, b) => {
    if (sort === 'salary') return (parseInt((b.average_salary ?? '0').replace(/\D/g,'')) || 0) - (parseInt((a.average_salary ?? '0').replace(/\D/g,'')) || 0)
    if (sort === 'growth') return (parseFloat(b.growth_rate ?? '0') || 0) - (parseFloat(a.growth_rate ?? '0') || 0)
    return b.match_score - a.match_score
  })

  if (loading) return (
    <Box sx={{ display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', minHeight: '80vh', gap: 2.5 }}>
      <CircularProgress size={44} sx={{ color: '#6366F1' }} />
      <Typography variant="body1" sx={{ color: '#71717A' }}>Analysing your profile…</Typography>
    </Box>
  )

  if (error) return (
    <Container maxWidth="md" sx={{ py: 8 }}>
      <Alert severity="error" sx={{ mb: 3 }}>{error}</Alert>
      <Button variant="outlined" onClick={() => navigate('/assessment')}>Retake Assessment</Button>
    </Container>
  )

  return (
    <Box sx={{ bgcolor: '#FAFAFA', minHeight: '100vh', pt: 10, pb: 8 }}>
      <Container maxWidth="md">

        {/* header */}
        <Box sx={{ mb: 6 }}>
          <Button startIcon={<ArrowBackIcon />} onClick={() => navigate('/assessment')}
            sx={{ color: '#71717A', mb: 2, '&:hover': { color: '#09090B' } }}>
            New assessment
          </Button>
          <Typography variant="h3" sx={{ mb: 1, fontSize: { xs: '1.8rem', md: '2.4rem' } }}>
            Your career matches
          </Typography>
          {profile && (
            <Typography variant="body1" sx={{ color: '#71717A' }}>
              {recs.length} paths matched for <strong style={{ color: '#09090B' }}>{profile.name}</strong>
              {' '}· based on {profile.skills.length} skills and {profile.interests.length} interests
            </Typography>
          )}
        </Box>

        {/* profile pills */}
        {profile && (
          <Box sx={{ display: 'flex', gap: 1, flexWrap: 'wrap', mb: 4 }}>
            {profile.skills.slice(0, 5).map((s) => (
              <Chip key={s} label={s} size="small"
                sx={{ bgcolor: '#6366F110', border: '1px solid #6366F130', color: '#4338CA', fontWeight: 600, fontSize: '0.75rem' }} />
            ))}
            {profile.skills.length > 5 && (
              <Chip label={`+${profile.skills.length - 5} skills`} size="small" variant="outlined" sx={{ color: '#71717A', borderColor: '#E4E4E7' }} />
            )}
          </Box>
        )}

        {/* sort controls */}
        <Box sx={{ display: 'flex', justifyContent: 'flex-end', mb: 3 }}>
          <FormControl size="small" sx={{ minWidth: 160 }}>
            <InputLabel><TuneIcon sx={{ fontSize: 14, mr: 0.5 }} />Sort</InputLabel>
            <Select value={sort} label="Sort" onChange={(e) => setSort(e.target.value as Sort)}
              sx={{ borderRadius: 2, bgcolor: '#fff', fontSize: '0.85rem' }}>
              <MenuItem value="score">Match Score</MenuItem>
              <MenuItem value="salary">Salary</MenuItem>
              <MenuItem value="growth">Growth Rate</MenuItem>
            </Select>
          </FormControl>
        </Box>

        {/* list */}
        <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1.5 }}>
          {sorted.map((c, i) => (
            <CareerRow key={c.career_id} career={c} rank={i} onClick={() => navigate(`/career/${c.career_id}`)} />
          ))}
        </Box>

      </Container>
    </Box>
  )
}
