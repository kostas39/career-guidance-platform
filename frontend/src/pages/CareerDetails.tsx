import React, { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import {
  Alert,
  Box,
  Button,
  Chip,
  CircularProgress,
  Container,
  Divider,
  Grid,
  Typography,
} from '@mui/material'
import ArrowBackIcon from '@mui/icons-material/ArrowBack'
import TrendingUpIcon from '@mui/icons-material/TrendingUp'
import AttachMoneyIcon from '@mui/icons-material/AttachMoney'
import SchoolIcon from '@mui/icons-material/School'
import CheckIcon from '@mui/icons-material/Check'
import ArrowForwardIcon from '@mui/icons-material/ArrowForward'
import LockOpenIcon from '@mui/icons-material/LockOpen'
import LockIcon from '@mui/icons-material/Lock'
import { getCareerDetails } from '../api/client'
import { Career, Certification, RoadmapPhase } from '../types'

/* ─── colour helpers ───────────────────────────────────── */

const PHASE_COLORS: Record<number, { dot: string; bg: string; border: string; label: string }> = {
  0: { dot: '#6366F1', bg: '#6366F108', border: '#6366F120', label: '#4338CA' },
  1: { dot: '#A855F7', bg: '#A855F708', border: '#A855F720', label: '#7E22CE' },
  2: { dot: '#22C55E', bg: '#22C55E08', border: '#22C55E20', label: '#15803D' },
}

const LEVEL_COLORS: Record<string, { bg: string; color: string }> = {
  Beginner:     { bg: '#F0FDF4', color: '#15803D' },
  Associate:    { bg: '#EFF6FF', color: '#1D4ED8' },
  Professional: { bg: '#F5F3FF', color: '#6D28D9' },
  Expert:       { bg: '#FFF7ED', color: '#C2410C' },
}

/* ─── sub-components ───────────────────────────────────── */

function InfoPill({ icon, label, value, color }: { icon: React.ReactNode; label: string; value: string; color?: string }) {
  return (
    <Box sx={{ display: 'flex', alignItems: 'center', gap: 1.5, px: 2.5, py: 1.75, borderRadius: 2.5, border: '1px solid #E4E4E7', bgcolor: '#fff' }}>
      <Box sx={{ color: color || '#6366F1', display: 'flex' }}>{icon}</Box>
      <Box>
        <Typography variant="caption" sx={{ color: '#A1A1AA', fontWeight: 600, fontSize: '0.65rem', textTransform: 'uppercase', letterSpacing: 0.75, display: 'block' }}>
          {label}
        </Typography>
        <Typography variant="body2" fontWeight={700} sx={{ color: '#09090B', mt: 0.25 }}>
          {value}
        </Typography>
      </Box>
    </Box>
  )
}

function RoadmapCard({ phase, index }: { phase: RoadmapPhase; index: number }) {
  const c = PHASE_COLORS[index] ?? PHASE_COLORS[2]
  return (
    <Box
      sx={{
        flex: 1,
        p: 3,
        borderRadius: 3,
        border: '1px solid',
        borderColor: c.border,
        bgcolor: c.bg,
        position: 'relative',
      }}
    >
      {/* phase label */}
      <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 2 }}>
        <Box sx={{ width: 8, height: 8, borderRadius: '50%', bgcolor: c.dot, flexShrink: 0 }} />
        <Typography variant="caption" sx={{ color: c.label, fontWeight: 700, fontSize: '0.65rem', letterSpacing: 1.5, textTransform: 'uppercase' }}>
          {phase.phase}
        </Typography>
      </Box>

      <Typography variant="subtitle1" fontWeight={700} sx={{ mb: 2, lineHeight: 1.3 }}>
        {phase.title}
      </Typography>

      <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1.25 }}>
        {phase.steps.map((step, i) => (
          <Box key={i} sx={{ display: 'flex', gap: 1.25, alignItems: 'flex-start' }}>
            <Box sx={{ width: 18, height: 18, borderRadius: '50%', bgcolor: `${c.dot}22`, border: `1px solid ${c.dot}44`, display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0, mt: 0.2 }}>
              <CheckIcon sx={{ fontSize: 10, color: c.dot }} />
            </Box>
            <Typography variant="body2" sx={{ color: '#3F3F46', lineHeight: 1.6, fontSize: '0.85rem' }}>
              {step}
            </Typography>
          </Box>
        ))}
      </Box>
    </Box>
  )
}

function CertCard({ cert }: { cert: Certification }) {
  const lc = LEVEL_COLORS[cert.level] ?? LEVEL_COLORS.Associate
  return (
    <Box
      sx={{
        p: 2.5,
        borderRadius: 2.5,
        border: '1px solid #E4E4E7',
        bgcolor: '#fff',
        transition: 'all 0.15s',
        '&:hover': { borderColor: '#6366F1', boxShadow: '0 4px 16px rgba(99,102,241,0.07)' },
      }}
    >
      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', mb: 1.5 }}>
        <Box sx={{ px: 1.5, py: 0.5, borderRadius: 1, bgcolor: lc.bg }}>
          <Typography variant="caption" sx={{ color: lc.color, fontWeight: 700, fontSize: '0.65rem', textTransform: 'uppercase', letterSpacing: 0.75 }}>
            {cert.level}
          </Typography>
        </Box>
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 0.5 }}>
          {cert.free
            ? <LockOpenIcon sx={{ fontSize: 13, color: '#22C55E' }} />
            : <LockIcon sx={{ fontSize: 13, color: '#A1A1AA' }} />}
          <Typography variant="caption" sx={{ color: cert.free ? '#22C55E' : '#A1A1AA', fontWeight: 600, fontSize: '0.7rem' }}>
            {cert.free ? 'Free' : 'Paid'}
          </Typography>
        </Box>
      </Box>

      <Typography variant="body2" fontWeight={700} sx={{ color: '#09090B', mb: 0.5, lineHeight: 1.4 }}>
        {cert.name}
      </Typography>
      <Typography variant="caption" sx={{ color: '#71717A', fontSize: '0.75rem' }}>
        {cert.provider}
      </Typography>
    </Box>
  )
}

/* ─── main component ───────────────────────────────────── */

export default function CareerDetails() {
  const { careerId } = useParams<{ careerId: string }>()
  const navigate = useNavigate()
  const [career, setCareer] = useState<Career | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    if (!careerId) return
    getCareerDetails(careerId)
      .then(setCareer)
      .catch(() => setError('Career not found.'))
      .finally(() => setLoading(false))
  }, [careerId])

  if (loading) return (
    <Box sx={{ display: 'flex', justifyContent: 'center', alignItems: 'center', minHeight: '80vh' }}>
      <CircularProgress sx={{ color: '#6366F1' }} />
    </Box>
  )

  if (error || !career) return (
    <Container maxWidth="md" sx={{ py: 8 }}>
      <Alert severity="error" sx={{ mb: 3 }}>{error || 'Not found'}</Alert>
      <Button startIcon={<ArrowBackIcon />} onClick={() => navigate(-1)}>Go back</Button>
    </Container>
  )

  return (
    <Box>

      {/* ── dark header ───────────────────────── */}
      <Box sx={{
        bgcolor: '#09090B', pt: 14, pb: 8,
        position: 'relative', overflow: 'hidden',
        '&::before': { content: '""', position: 'absolute', top: '-30%', right: '-5%', width: '400px', height: '400px', borderRadius: '50%', background: 'radial-gradient(circle, rgba(99,102,241,0.12) 0%, transparent 70%)', pointerEvents: 'none' },
      }}>
        <Container maxWidth="lg">
          <Button startIcon={<ArrowBackIcon />} onClick={() => navigate(-1)}
            sx={{ color: '#52525B', mb: 3, '&:hover': { color: '#FAFAFA', bgcolor: '#18181B' } }}>
            Back to results
          </Button>
          <Box sx={{ display: 'flex', gap: 1.5, mb: 3, flexWrap: 'wrap' }}>
            <Box sx={{ px: 2, py: 0.75, borderRadius: 99, border: '1px solid #27272A', bgcolor: '#18181B' }}>
              <Typography variant="caption" sx={{ color: '#A1A1AA', fontWeight: 600, fontSize: '0.75rem' }}>{career.industry}</Typography>
            </Box>
            <Box sx={{ px: 2, py: 0.75, borderRadius: 99, border: '1px solid #27272A', bgcolor: '#18181B' }}>
              <Typography variant="caption" sx={{ color: '#A1A1AA', fontWeight: 600, fontSize: '0.75rem' }}>{career.preferred_education}</Typography>
            </Box>
          </Box>
          <Typography variant="h2" sx={{ color: '#FAFAFA', mb: 2, fontSize: { xs: '2rem', md: '2.8rem' } }}>
            {career.title}
          </Typography>
          <Typography variant="body1" sx={{ color: '#71717A', maxWidth: 600, lineHeight: 1.75 }}>
            {career.description}
          </Typography>
        </Container>
      </Box>

      {/* ── info pills ────────────────────────── */}
      <Box sx={{ bgcolor: '#FAFAFA', borderBottom: '1px solid #F4F4F5', py: 3 }}>
        <Container maxWidth="lg">
          <Box sx={{ display: 'flex', gap: 2, flexWrap: 'wrap' }}>
            {career.average_salary && <InfoPill icon={<AttachMoneyIcon sx={{ fontSize: 18 }} />} label="Avg Salary" value={career.average_salary} color="#22C55E" />}
            {career.growth_rate    && <InfoPill icon={<TrendingUpIcon   sx={{ fontSize: 18 }} />} label="Job Growth" value={career.growth_rate}    color="#6366F1" />}
            <InfoPill icon={<SchoolIcon sx={{ fontSize: 18 }} />} label="Education" value={career.preferred_education} />
          </Box>
        </Container>
      </Box>

      {/* ── main body ─────────────────────────── */}
      <Box sx={{ bgcolor: '#fff', py: 8 }}>
        <Container maxWidth="lg">
          <Grid container spacing={6}>

            {/* left column */}
            <Grid item xs={12} md={8}>

              {/* required skills */}
              <Box sx={{ mb: 7 }}>
                <Typography variant="overline" sx={{ color: '#6366F1', fontWeight: 700, letterSpacing: 2, fontSize: '0.65rem' }}>
                  REQUIRED SKILLS
                </Typography>
                <Typography variant="h5" sx={{ mt: 1, mb: 3 }}>What you need to succeed</Typography>
                <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 1 }}>
                  {career.required_skills.map((sk) => (
                    <Chip key={sk} label={sk}
                      sx={{ bgcolor: '#FAFAFA', border: '1px solid #E4E4E7', color: '#3F3F46', fontWeight: 500, borderRadius: 2, fontSize: '0.82rem' }} />
                  ))}
                </Box>
              </Box>

              <Divider sx={{ mb: 7 }} />

              {/* roadmap */}
              {career.roadmap.length > 0 && (
                <Box sx={{ mb: 7 }}>
                  <Typography variant="overline" sx={{ color: '#6366F1', fontWeight: 700, letterSpacing: 2, fontSize: '0.65rem' }}>
                    CAREER ROADMAP
                  </Typography>
                  <Typography variant="h5" sx={{ mt: 1, mb: 1 }}>Your path from start to senior</Typography>
                  <Typography variant="body2" sx={{ color: '#71717A', mb: 4 }}>
                    Three phases to guide your journey — whether you're just starting or looking to advance.
                  </Typography>
                  <Box sx={{ display: 'flex', flexDirection: { xs: 'column', md: 'row' }, gap: 2, alignItems: 'stretch' }}>
                    {career.roadmap.map((phase, i) => (
                      <RoadmapCard key={i} phase={phase} index={i} />
                    ))}
                  </Box>
                </Box>
              )}

              {career.roadmap.length > 0 && <Divider sx={{ mb: 7 }} />}

              {/* certifications */}
              {career.certifications.length > 0 && (
                <Box>
                  <Typography variant="overline" sx={{ color: '#A855F7', fontWeight: 700, letterSpacing: 2, fontSize: '0.65rem' }}>
                    CERTIFICATIONS
                  </Typography>
                  <Typography variant="h5" sx={{ mt: 1, mb: 1 }}>Valuable qualifications to pursue</Typography>
                  <Typography variant="body2" sx={{ color: '#71717A', mb: 4 }}>
                    Industry-recognised credentials that strengthen your profile in this field.
                  </Typography>
                  <Grid container spacing={2}>
                    {career.certifications.map((cert, i) => (
                      <Grid item xs={12} sm={6} key={i}>
                        <CertCard cert={cert} />
                      </Grid>
                    ))}
                  </Grid>
                </Box>
              )}
            </Grid>

            {/* right sidebar */}
            <Grid item xs={12} md={4}>
              <Box sx={{ position: 'sticky', top: 100, p: 3.5, borderRadius: 4, border: '1px solid #E4E4E7', bgcolor: '#FAFAFA' }}>
                <Typography variant="subtitle1" fontWeight={700} sx={{ mb: 3 }}>Role overview</Typography>
                {[
                  { label: 'Industry',     val: career.industry },
                  { label: 'Education',    val: career.preferred_education },
                  { label: 'Salary',       val: career.average_salary || 'N/A' },
                  { label: '10-yr growth', val: career.growth_rate    || 'N/A' },
                  { label: 'Roadmap',      val: `${career.roadmap.length} phases` },
                  { label: 'Certifications', val: `${career.certifications.length} listed` },
                ].map(({ label, val }, i, arr) => (
                  <Box key={label} sx={{ py: 1.75, borderBottom: i < arr.length - 1 ? '1px solid #E4E4E7' : 'none' }}>
                    <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                      <Typography variant="caption" sx={{ color: '#A1A1AA', fontWeight: 600, fontSize: '0.72rem', textTransform: 'uppercase', letterSpacing: 0.5 }}>
                        {label}
                      </Typography>
                      <Typography variant="body2" fontWeight={600} sx={{ color: '#09090B' }}>{val}</Typography>
                    </Box>
                  </Box>
                ))}

                <Box sx={{ mt: 3.5, display: 'flex', flexDirection: 'column', gap: 1.5 }}>
                  <Button fullWidth variant="contained" endIcon={<ArrowForwardIcon />} onClick={() => navigate(-1)}>
                    Back to my matches
                  </Button>
                  <Button fullWidth variant="outlined" onClick={() => navigate('/assessment')}
                    sx={{ borderColor: '#E4E4E7', color: '#52525B', '&:hover': { bgcolor: '#09090B', color: '#fff', borderColor: '#09090B' } }}>
                    New assessment
                  </Button>
                </Box>
              </Box>
            </Grid>

          </Grid>
        </Container>
      </Box>
    </Box>
  )
}
