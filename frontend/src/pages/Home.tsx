import React from 'react'
import { useNavigate } from 'react-router-dom'
import { Box, Button, Chip, Container, Grid, Typography } from '@mui/material'
import ArrowForwardIcon from '@mui/icons-material/ArrowForward'
import AutoAwesomeIcon from '@mui/icons-material/AutoAwesome'
import BoltIcon from '@mui/icons-material/Bolt'
import AccountTreeIcon from '@mui/icons-material/AccountTree'
import CloudDoneIcon from '@mui/icons-material/CloudDone'
import TuneIcon from '@mui/icons-material/Tune'

/* ─── tiny reusable pieces ─────────────────────────────── */

function GradientText({ children }: { children: React.ReactNode }) {
  return (
    <Box
      component="span"
      sx={{
        background: 'linear-gradient(90deg, #6366F1 0%, #A855F7 100%)',
        WebkitBackgroundClip: 'text',
        WebkitTextFillColor: 'transparent',
        backgroundClip: 'text',
      }}
    >
      {children}
    </Box>
  )
}

function SampleCard() {
  const careers = [
    { title: 'Software Engineer',    score: 94, tag: 'Technology',  color: '#6366F1' },
    { title: 'Data Scientist',       score: 88, tag: 'Technology',  color: '#8B5CF6' },
    { title: 'AI Engineer',          score: 81, tag: 'Technology',  color: '#A855F7' },
    { title: 'DevOps Engineer',      score: 73, tag: 'Cloud',       color: '#6366F1' },
  ]
  return (
    <Box
      sx={{
        bgcolor: '#18181B',
        border: '1px solid #27272A',
        borderRadius: 3,
        p: 3,
        width: '100%',
        maxWidth: 360,
      }}
    >
      <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 2.5 }}>
        <Box sx={{ width: 8, height: 8, borderRadius: '50%', bgcolor: '#22C55E' }} />
        <Typography variant="caption" sx={{ color: '#52525B', fontWeight: 600, letterSpacing: 1, textTransform: 'uppercase', fontSize: '0.65rem' }}>
          ML results · live preview
        </Typography>
      </Box>
      {careers.map((c, i) => (
        <Box
          key={i}
          sx={{
            display: 'flex',
            alignItems: 'center',
            gap: 2,
            py: 1.5,
            borderBottom: i < careers.length - 1 ? '1px solid #27272A' : 'none',
          }}
        >
          <Box
            sx={{
              width: 36,
              height: 36,
              borderRadius: 1.5,
              bgcolor: `${c.color}22`,
              border: `1px solid ${c.color}44`,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              flexShrink: 0,
            }}
          >
            <Typography sx={{ color: c.color, fontWeight: 800, fontSize: '0.75rem' }}>
              {i + 1}
            </Typography>
          </Box>
          <Box sx={{ flex: 1, minWidth: 0 }}>
            <Typography variant="body2" sx={{ color: '#E4E4E7', fontWeight: 600, fontSize: '0.85rem' }} noWrap>
              {c.title}
            </Typography>
            <Typography variant="caption" sx={{ color: '#52525B', fontSize: '0.7rem' }}>
              {c.tag}
            </Typography>
          </Box>
          <Box
            sx={{
              px: 1.5,
              py: 0.5,
              borderRadius: 1,
              bgcolor: i === 0 ? '#22C55E22' : '#27272A',
              border: i === 0 ? '1px solid #22C55E44' : '1px solid transparent',
            }}
          >
            <Typography sx={{ color: i === 0 ? '#22C55E' : '#71717A', fontWeight: 700, fontSize: '0.75rem' }}>
              {c.score}%
            </Typography>
          </Box>
        </Box>
      ))}
      <Box sx={{ mt: 2.5, p: 1.5, borderRadius: 1.5, bgcolor: '#6366F111', border: '1px solid #6366F122' }}>
        <Typography variant="caption" sx={{ color: '#818CF8', fontSize: '0.7rem', fontWeight: 500 }}>
          Based on 6 skills · 4 interests matched
        </Typography>
      </Box>
    </Box>
  )
}

/* ─── bento card helpers ────────────────────────────────── */

interface BentoCardProps {
  children: React.ReactNode
  dark?: boolean
  sx?: object
}
function BentoCard({ children, dark = false, sx = {} }: BentoCardProps) {
  return (
    <Box
      sx={{
        borderRadius: '16px',
        border: '1px solid',
        borderColor: dark ? '#27272A' : '#E4E4E7',
        bgcolor: dark ? '#09090B' : '#fff',
        p: { xs: 3, md: 4 },
        height: '100%',
        transition: 'transform 0.2s, box-shadow 0.2s',
        '&:hover': {
          transform: 'translateY(-2px)',
          boxShadow: dark
            ? '0 20px 40px rgba(0,0,0,0.5)'
            : '0 10px 30px rgba(99,102,241,0.08)',
        },
        ...sx,
      }}
    >
      {children}
    </Box>
  )
}

function BentoIcon({ icon, color = '#6366F1', bg = '#6366F111' }: { icon: React.ReactNode; color?: string; bg?: string }) {
  return (
    <Box sx={{ width: 44, height: 44, borderRadius: 2, bgcolor: bg, display: 'flex', alignItems: 'center', justifyContent: 'center', mb: 2.5, color }}>
      {icon}
    </Box>
  )
}

/* ─── tech stack strip ──────────────────────────────────── */

const STACK = [
  { label: 'FastAPI', dot: '#22C55E' },
  { label: 'React + TypeScript', dot: '#60A5FA' },
  { label: 'scikit-learn', dot: '#F59E0B' },
  { label: 'TF-IDF', dot: '#A855F7' },
  { label: 'Docker', dot: '#60A5FA' },
  { label: 'Kubernetes', dot: '#6366F1' },
  { label: 'Azure AKS', dot: '#38BDF8' },
]

/* ─── career domains ────────────────────────────────────── */

const DOMAINS = [
  { name: 'Technology',         count: 13 },
  { name: 'Healthcare',         count: 5  },
  { name: 'Engineering',        count: 4  },
  { name: 'Business & Finance', count: 5  },
  { name: 'Education',          count: 3  },
  { name: 'Creative & Arts',    count: 5  },
  { name: 'Science',            count: 3  },
  { name: 'Legal',              count: 2  },
  { name: 'Social Services',    count: 2  },
  { name: 'Trades',             count: 3  },
  { name: 'Hospitality',        count: 2  },
]

/* ─── main component ────────────────────────────────────── */

export default function Home() {
  const navigate = useNavigate()

  const scrollToDomains = () => {
    document.getElementById('career-domains')?.scrollIntoView({ behavior: 'smooth' })
  }

  return (
    <Box>

      {/* ════════════════════════════════════════════════
          HERO
      ════════════════════════════════════════════════ */}
      <Box
        sx={{
          bgcolor: '#09090B',
          minHeight: '100vh',
          display: 'flex',
          alignItems: 'center',
          position: 'relative',
          overflow: 'hidden',
          pt: { xs: 12, md: 8 },
          pb: { xs: 10, md: 8 },
          '&::before': {
            content: '""',
            position: 'absolute',
            top: '-20%',
            left: '30%',
            width: '700px',
            height: '700px',
            borderRadius: '50%',
            background: 'radial-gradient(circle, rgba(99,102,241,0.12) 0%, transparent 65%)',
            pointerEvents: 'none',
          },
          '&::after': {
            content: '""',
            position: 'absolute',
            bottom: '-10%',
            right: '5%',
            width: '400px',
            height: '400px',
            borderRadius: '50%',
            background: 'radial-gradient(circle, rgba(168,85,247,0.08) 0%, transparent 65%)',
            pointerEvents: 'none',
          },
        }}
      >
        <Container maxWidth="lg" sx={{ position: 'relative', zIndex: 1 }}>
          <Grid container spacing={{ xs: 6, md: 8 }} alignItems="center">

            {/* Left */}
            <Grid item xs={12} md={6}>
              <Box
                sx={{
                  display: 'inline-flex',
                  alignItems: 'center',
                  gap: 1,
                  px: 2,
                  py: 0.75,
                  borderRadius: 99,
                  border: '1px solid #27272A',
                  bgcolor: '#18181B',
                  mb: 4,
                }}
              >
                <AutoAwesomeIcon sx={{ fontSize: 14, color: '#A855F7' }} />
                <Typography variant="caption" sx={{ color: '#A1A1AA', fontWeight: 500, fontSize: '0.8rem' }}>
                  AI-Powered Career Guidance · UWL Final Year Project
                </Typography>
              </Box>

              <Typography
                variant="h1"
                sx={{
                  fontSize: { xs: '2.8rem', sm: '3.5rem', md: '4.2rem' },
                  color: '#FAFAFA',
                  mb: 3,
                }}
              >
                Find the career<br />
                you were <GradientText>built for.</GradientText>
              </Typography>

              <Typography
                variant="body1"
                sx={{ color: '#71717A', fontSize: { xs: '1rem', md: '1.1rem' }, mb: 5, maxWidth: 460, lineHeight: 1.75 }}
              >
                A machine learning platform that analyses your skills and interests to surface personalised career paths — built with content-based filtering and deployed on Kubernetes.
              </Typography>

              <Box sx={{ display: 'flex', gap: 2, flexWrap: 'wrap' }}>
                <Button
                  variant="contained"
                  size="large"
                  endIcon={<ArrowForwardIcon />}
                  onClick={() => navigate('/assessment')}
                  sx={{ px: 3.5 }}
                >
                  Start Assessment
                </Button>
                <Button
                  variant="outlined"
                  size="large"
                  onClick={scrollToDomains}
                  sx={{
                    borderColor: '#27272A',
                    color: '#A1A1AA',
                    '&:hover': { borderColor: '#52525B', bgcolor: '#18181B', color: '#FAFAFA' },
                    px: 3.5,
                  }}
                >
                  Browse Careers
                </Button>
              </Box>
            </Grid>

            {/* Right — floating demo card */}
            <Grid item xs={12} md={6} sx={{ display: 'flex', justifyContent: { xs: 'center', md: 'flex-end' } }}>
              <Box sx={{ position: 'relative' }}>
                {/* glow behind card */}
                <Box sx={{ position: 'absolute', inset: -40, background: 'radial-gradient(circle, rgba(99,102,241,0.15) 0%, transparent 70%)', pointerEvents: 'none' }} />
                <SampleCard />
              </Box>
            </Grid>

          </Grid>
        </Container>
      </Box>

      {/* ════════════════════════════════════════════════
          TECH STACK STRIP
      ════════════════════════════════════════════════ */}
      <Box sx={{ bgcolor: '#09090B', borderTop: '1px solid #18181B', borderBottom: '1px solid #27272A', py: 3 }}>
        <Container maxWidth="lg">
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 4, flexWrap: 'wrap', justifyContent: { xs: 'center', md: 'flex-start' } }}>
            <Typography variant="caption" sx={{ color: '#3F3F46', fontWeight: 600, letterSpacing: 1.5, textTransform: 'uppercase', fontSize: '0.65rem', flexShrink: 0 }}>
              Built with
            </Typography>
            {STACK.map((s) => (
              <Box key={s.label} sx={{ display: 'flex', alignItems: 'center', gap: 0.75 }}>
                <Box sx={{ width: 6, height: 6, borderRadius: '50%', bgcolor: s.dot, flexShrink: 0 }} />
                <Typography variant="caption" sx={{ color: '#52525B', fontWeight: 500, fontSize: '0.8rem', whiteSpace: 'nowrap' }}>
                  {s.label}
                </Typography>
              </Box>
            ))}
          </Box>
        </Container>
      </Box>

      {/* ════════════════════════════════════════════════
          BENTO FEATURES
      ════════════════════════════════════════════════ */}
      <Box sx={{ bgcolor: '#FAFAFA', py: { xs: 10, md: 16 } }}>
        <Container maxWidth="lg">

          <Box sx={{ mb: 10 }}>
            <Typography variant="overline" sx={{ color: '#6366F1', fontWeight: 700, letterSpacing: 2, fontSize: '0.7rem' }}>
              PLATFORM CAPABILITIES
            </Typography>
            <Typography variant="h2" sx={{ fontSize: { xs: '2rem', md: '2.8rem' }, mt: 1, mb: 2 }}>
              Not a career quiz.
            </Typography>
            <Typography variant="h2" sx={{ fontSize: { xs: '2rem', md: '2.8rem' }, color: '#71717A' }}>
              A recommendation engine.
            </Typography>
          </Box>

          {/* Row 1 */}
          <Grid container spacing={2} sx={{ mb: 2 }}>

            {/* Large card — AI Matching */}
            <Grid item xs={12} md={7}>
              <BentoCard dark sx={{ height: { md: 380 } }}>
                <BentoIcon icon={<AutoAwesomeIcon sx={{ fontSize: 22 }} />} color="#818CF8" bg="#6366F111" />
                <Typography variant="h5" sx={{ color: '#FAFAFA', mb: 1 }}>
                  Personalised AI Matching
                </Typography>
                <Typography variant="body2" sx={{ color: '#71717A', mb: 3.5, maxWidth: 380 }}>
                  TF-IDF vectorises your profile. Cosine similarity ranks 46 career paths. You get a score, not a guess.
                </Typography>

                {/* Mini pipeline */}
                <Box sx={{ display: 'flex', alignItems: 'center', gap: 1.5, flexWrap: 'wrap' }}>
                  {['Skills input', 'TF-IDF', 'Cosine sim.', 'Ranked results'].map((step, i, arr) => (
                    <React.Fragment key={step}>
                      <Box sx={{ px: 1.5, py: 0.75, borderRadius: 1.5, bgcolor: '#18181B', border: '1px solid #27272A' }}>
                        <Typography variant="caption" sx={{ color: '#A1A1AA', fontWeight: 600, fontSize: '0.72rem', whiteSpace: 'nowrap' }}>
                          {step}
                        </Typography>
                      </Box>
                      {i < arr.length - 1 && (
                        <Typography sx={{ color: '#3F3F46', fontSize: '0.8rem' }}>→</Typography>
                      )}
                    </React.Fragment>
                  ))}
                </Box>
              </BentoCard>
            </Grid>

            {/* Stat cards column */}
            <Grid item xs={12} md={5}>
              <Grid container spacing={2} sx={{ height: '100%' }}>
                <Grid item xs={6}>
                  <BentoCard sx={{ height: { md: 180 }, display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
                    <Typography variant="caption" sx={{ color: '#A1A1AA', fontWeight: 600, fontSize: '0.7rem', letterSpacing: 1, textTransform: 'uppercase' }}>
                      Career paths
                    </Typography>
                    <Box>
                      <Typography sx={{ fontSize: '3rem', fontWeight: 800, letterSpacing: '-0.04em', color: '#09090B', lineHeight: 1 }}>
                        46<Typography component="span" sx={{ fontSize: '1.5rem', color: '#6366F1' }}>+</Typography>
                      </Typography>
                      <Typography variant="caption" sx={{ color: '#A1A1AA', fontSize: '0.75rem' }}>across 11 industries</Typography>
                    </Box>
                  </BentoCard>
                </Grid>
                <Grid item xs={6}>
                  <BentoCard sx={{ height: { md: 180 }, display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
                    <Typography variant="caption" sx={{ color: '#A1A1AA', fontWeight: 600, fontSize: '0.7rem', letterSpacing: 1, textTransform: 'uppercase' }}>
                      Response time
                    </Typography>
                    <Box>
                      <Typography sx={{ fontSize: '3rem', fontWeight: 800, letterSpacing: '-0.04em', color: '#09090B', lineHeight: 1 }}>
                        &lt;1<Typography component="span" sx={{ fontSize: '1.5rem', color: '#22C55E' }}>s</Typography>
                      </Typography>
                      <Typography variant="caption" sx={{ color: '#A1A1AA', fontSize: '0.75rem' }}>inference per request</Typography>
                    </Box>
                  </BentoCard>
                </Grid>
                <Grid item xs={12}>
                  <BentoCard sx={{ height: { md: 180 } }}>
                    <BentoIcon icon={<TuneIcon sx={{ fontSize: 20 }} />} color="#22C55E" bg="#22C55E11" />
                    <Typography variant="subtitle1" fontWeight={700} gutterBottom>
                      Content-Based Filtering
                    </Typography>
                    <Typography variant="body2" sx={{ color: '#71717A', fontSize: '0.85rem' }}>
                      No user history needed. Works on your first visit with just skills &amp; interests.
                    </Typography>
                  </BentoCard>
                </Grid>
              </Grid>
            </Grid>
          </Grid>

          {/* Row 2 */}
          <Grid container spacing={2}>
            <Grid item xs={12} md={4}>
              <BentoCard>
                <BentoIcon icon={<AccountTreeIcon sx={{ fontSize: 20 }} />} color="#A855F7" bg="#A855F711" />
                <Typography variant="subtitle1" fontWeight={700} gutterBottom>
                  4-Step Assessment
                </Typography>
                <Typography variant="body2" sx={{ color: '#71717A', fontSize: '0.85rem' }}>
                  Structured questionnaire collects skills, interests, education level, and work preferences before analysis.
                </Typography>
              </BentoCard>
            </Grid>
            <Grid item xs={12} md={4}>
              <BentoCard>
                <BentoIcon icon={<BoltIcon sx={{ fontSize: 20 }} />} color="#F59E0B" bg="#F59E0B11" />
                <Typography variant="subtitle1" fontWeight={700} gutterBottom>
                  Transparent Scores
                </Typography>
                <Typography variant="body2" sx={{ color: '#71717A', fontSize: '0.85rem' }}>
                  Every recommendation comes with a cosine similarity score, matching skills list, salary data, and growth rate.
                </Typography>
              </BentoCard>
            </Grid>
            <Grid item xs={12} md={4}>
              <BentoCard dark>
                <BentoIcon icon={<CloudDoneIcon sx={{ fontSize: 20 }} />} color="#38BDF8" bg="#38BDF811" />
                <Typography variant="subtitle1" fontWeight={700} sx={{ color: '#FAFAFA' }} gutterBottom>
                  Azure Kubernetes Service
                </Typography>
                <Typography variant="body2" sx={{ color: '#71717A', fontSize: '0.85rem' }}>
                  All three services — frontend, backend API, ML inference — containerised and orchestrated on AKS with HPA.
                </Typography>
              </BentoCard>
            </Grid>
          </Grid>

        </Container>
      </Box>

      {/* ════════════════════════════════════════════════
          HOW IT WORKS — horizontal numbered steps
      ════════════════════════════════════════════════ */}
      <Box sx={{ bgcolor: '#fff', py: { xs: 10, md: 14 }, borderTop: '1px solid #F4F4F5' }}>
        <Container maxWidth="lg">
          <Box sx={{ mb: 8 }}>
            <Typography variant="overline" sx={{ color: '#6366F1', fontWeight: 700, letterSpacing: 2, fontSize: '0.7rem' }}>
              HOW IT WORKS
            </Typography>
            <Typography variant="h2" sx={{ fontSize: { xs: '2rem', md: '2.8rem' }, mt: 1 }}>
              From profile to career in 3 steps.
            </Typography>
          </Box>

          <Grid container spacing={0}>
            {[
              {
                n: '01',
                title: 'Complete your profile',
                body: 'Fill in a 4-step assessment covering your skills, academic background, interests, and career values.',
                color: '#6366F1',
              },
              {
                n: '02',
                title: 'ML runs the analysis',
                body: 'Your profile is vectorised with TF-IDF and compared to 46 career profiles using cosine similarity.',
                color: '#A855F7',
              },
              {
                n: '03',
                title: 'Explore your matches',
                body: 'Ranked career recommendations with match scores, salary data, growth trends, and next-step guidance.',
                color: '#22C55E',
              },
            ].map((step, i, arr) => (
              <Grid item xs={12} md={4} key={step.n}>
                <Box
                  sx={{
                    pr: { md: 5 },
                    pl: { md: i > 0 ? 5 : 0 },
                    pt: { xs: i > 0 ? 5 : 0, md: 0 },
                    borderLeft: { md: i > 0 ? '1px solid #F4F4F5' : 'none' },
                    borderTop: { xs: i > 0 ? '1px solid #F4F4F5' : 'none', md: 'none' },
                    height: '100%',
                  }}
                >
                  <Typography
                    sx={{ fontSize: '3.5rem', fontWeight: 800, letterSpacing: '-0.04em', color: step.color, lineHeight: 1, mb: 2, opacity: 0.3 }}
                  >
                    {step.n}
                  </Typography>
                  <Typography variant="h6" fontWeight={700} gutterBottom>
                    {step.title}
                  </Typography>
                  <Typography variant="body2" sx={{ color: '#71717A', lineHeight: 1.7 }}>
                    {step.body}
                  </Typography>
                </Box>
              </Grid>
            ))}
          </Grid>
        </Container>
      </Box>

      {/* ════════════════════════════════════════════════
          CAREER DOMAINS
      ════════════════════════════════════════════════ */}
      <Box id="career-domains" sx={{ bgcolor: '#FAFAFA', py: { xs: 10, md: 14 }, borderTop: '1px solid #F4F4F5' }}>
        <Container maxWidth="lg">
          <Grid container spacing={6} alignItems="center">
            <Grid item xs={12} md={4}>
              <Typography variant="overline" sx={{ color: '#6366F1', fontWeight: 700, letterSpacing: 2, fontSize: '0.7rem' }}>
                COVERAGE
              </Typography>
              <Typography variant="h3" sx={{ mt: 1, mb: 2, fontSize: { xs: '1.8rem', md: '2.2rem' } }}>
                11 industries.<br />46 career paths.
              </Typography>
              <Typography variant="body1" sx={{ color: '#71717A', mb: 4 }}>
                From software engineering to social work — the model covers every major sector relevant to university graduates.
              </Typography>
              <Button variant="outlined" endIcon={<ArrowForwardIcon />} onClick={() => navigate('/assessment')}
                sx={{ borderColor: '#E4E4E7', color: '#09090B', '&:hover': { bgcolor: '#09090B', color: '#fff', borderColor: '#09090B' } }}>
                Start matching
              </Button>
            </Grid>
            <Grid item xs={12} md={8}>
              <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 1.5 }}>
                {DOMAINS.map((d) => (
                  <Box
                    key={d.name}
                    sx={{
                      display: 'flex',
                      alignItems: 'center',
                      gap: 1.5,
                      px: 2,
                      py: 1.25,
                      borderRadius: 99,
                      border: '1px solid #E4E4E7',
                      bgcolor: '#fff',
                      transition: 'all 0.15s',
                      cursor: 'default',
                      '&:hover': { borderColor: '#6366F1', bgcolor: '#6366F108' },
                    }}
                  >
                    <Typography variant="body2" fontWeight={500} sx={{ color: '#09090B' }}>
                      {d.name}
                    </Typography>
                    <Box sx={{ px: 1, py: 0.25, borderRadius: 99, bgcolor: '#F4F4F5' }}>
                      <Typography variant="caption" sx={{ color: '#71717A', fontWeight: 600, fontSize: '0.7rem' }}>
                        {d.count}
                      </Typography>
                    </Box>
                  </Box>
                ))}
              </Box>
            </Grid>
          </Grid>
        </Container>
      </Box>

      {/* ════════════════════════════════════════════════
          CTA
      ════════════════════════════════════════════════ */}
      <Box sx={{ bgcolor: '#09090B', py: { xs: 10, md: 16 }, position: 'relative', overflow: 'hidden',
        '&::before': { content: '""', position: 'absolute', top: '50%', left: '50%', transform: 'translate(-50%,-50%)', width: '600px', height: '600px', borderRadius: '50%', background: 'radial-gradient(circle, rgba(99,102,241,0.12) 0%, transparent 65%)', pointerEvents: 'none' },
      }}>
        <Container maxWidth="md" sx={{ textAlign: 'center', position: 'relative', zIndex: 1 }}>
          <Typography variant="h2" sx={{ color: '#FAFAFA', fontSize: { xs: '2.2rem', md: '3.2rem' }, mb: 3 }}>
            Ready to find your path?
          </Typography>
          <Typography variant="body1" sx={{ color: '#52525B', mb: 6, fontSize: '1.1rem', maxWidth: 480, mx: 'auto' }}>
            Complete a 4-step assessment. Get ranked career recommendations instantly.
          </Typography>
          <Button
            variant="contained"
            size="large"
            endIcon={<ArrowForwardIcon />}
            onClick={() => navigate('/assessment')}
            sx={{ px: 4 }}
          >
            Start Free Assessment
          </Button>
          <Box sx={{ display: 'flex', justifyContent: 'center', gap: 4, mt: 5, flexWrap: 'wrap' }}>
            {['No account needed', 'Instant results', 'Free to use'].map((t) => (
              <Typography key={t} variant="caption" sx={{ color: '#3F3F46', fontWeight: 500, fontSize: '0.8rem' }}>
                · {t}
              </Typography>
            ))}
          </Box>
        </Container>
      </Box>

    </Box>
  )
}
