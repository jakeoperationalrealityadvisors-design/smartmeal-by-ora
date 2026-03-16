import { useState, useEffect, useCallback, useRef } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { Button } from '../components/ui/button';
import { Card, CardContent } from '../components/ui/card';
import { Badge } from '../components/ui/badge';
import { Progress } from '../components/ui/progress';
import {
  X,
  ChevronLeft,
  ChevronRight,
  Play,
  Pause,
  RotateCcw,
  Volume2,
  VolumeX,
  Clock,
  Users,
  Utensils,
  Check,
  ListOrdered
} from 'lucide-react';
import { toast } from 'sonner';

const API = process.env.REACT_APP_BACKEND_URL + '/api';

const CookMode = () => {
  const { recipeId } = useParams();
  const navigate = useNavigate();
  
  const [recipe, setRecipe] = useState(null);
  const [currentStep, setCurrentStep] = useState(0);
  const [loading, setLoading] = useState(true);
  const [showIngredients, setShowIngredients] = useState(false);
  
  // Timer state
  const [timerActive, setTimerActive] = useState(false);
  const [timerSeconds, setTimerSeconds] = useState(0);
  const [initialTimerSeconds, setInitialTimerSeconds] = useState(0);
  const timerRef = useRef(null);
  
  // Voice state
  const [voiceEnabled, setVoiceEnabled] = useState(false);
  const [isSpeaking, setIsSpeaking] = useState(false);
  
  // Wake lock
  const wakeLockRef = useRef(null);

  useEffect(() => {
    fetchCookModeData();
    requestWakeLock();
    
    return () => {
      releaseWakeLock();
      if (timerRef.current) clearInterval(timerRef.current);
      window.speechSynthesis?.cancel();
    };
  }, [recipeId]);

  // Timer effect
  useEffect(() => {
    if (timerActive && timerSeconds > 0) {
      timerRef.current = setInterval(() => {
        setTimerSeconds(prev => {
          if (prev <= 1) {
            setTimerActive(false);
            playTimerAlert();
            return 0;
          }
          return prev - 1;
        });
      }, 1000);
    } else {
      if (timerRef.current) clearInterval(timerRef.current);
    }
    
    return () => {
      if (timerRef.current) clearInterval(timerRef.current);
    };
  }, [timerActive]);

  const fetchCookModeData = async () => {
    try {
      const res = await fetch(`${API}/recipes/${recipeId}/cook-mode`, {
        credentials: 'include'
      });
      
      if (res.ok) {
        const data = await res.json();
        setRecipe(data);
        
        // Set timer if current step has one
        if (data.steps?.[0]?.timer_seconds) {
          setTimerSeconds(data.steps[0].timer_seconds);
          setInitialTimerSeconds(data.steps[0].timer_seconds);
        }
      } else {
        toast.error('Recipe not found');
        navigate('/recipes');
      }
    } catch (error) {
      console.error('Failed to fetch cook mode data:', error);
      toast.error('Failed to load recipe');
    } finally {
      setLoading(false);
    }
  };

  const requestWakeLock = async () => {
    try {
      if ('wakeLock' in navigator) {
        wakeLockRef.current = await navigator.wakeLock.request('screen');
      }
    } catch (err) {
      // console.log('Wake lock not supported or denied');
    }
  };

  const releaseWakeLock = async () => {
    if (wakeLockRef.current) {
      await wakeLockRef.current.release();
      wakeLockRef.current = null;
    }
  };

  const playTimerAlert = () => {
    // Play a sound or vibrate
    if (navigator.vibrate) {
      navigator.vibrate([200, 100, 200, 100, 200]);
    }
    toast.success('Timer complete!', { duration: 5000 });
    
    // Speak alert
    if (voiceEnabled && 'speechSynthesis' in window) {
      const utterance = new SpeechSynthesisUtterance('Timer complete! Ready for the next step.');
      window.speechSynthesis.speak(utterance);
    }
  };

  const speakStep = useCallback((stepText) => {
    if (!voiceEnabled || !('speechSynthesis' in window)) return;
    
    window.speechSynthesis.cancel();
    const utterance = new SpeechSynthesisUtterance(stepText);
    utterance.rate = 0.9;
    utterance.onstart = () => setIsSpeaking(true);
    utterance.onend = () => setIsSpeaking(false);
    window.speechSynthesis.speak(utterance);
  }, [voiceEnabled]);

  const goToStep = (stepIndex) => {
    if (stepIndex < 0 || stepIndex >= recipe?.steps?.length) return;
    
    setCurrentStep(stepIndex);
    setTimerActive(false);
    
    const step = recipe.steps[stepIndex];
    if (step?.timer_seconds) {
      setTimerSeconds(step.timer_seconds);
      setInitialTimerSeconds(step.timer_seconds);
    } else {
      setTimerSeconds(0);
      setInitialTimerSeconds(0);
    }
    
    if (voiceEnabled) {
      speakStep(step.instruction);
    }
  };

  const formatTime = (seconds) => {
    const hrs = Math.floor(seconds / 3600);
    const mins = Math.floor((seconds % 3600) / 60);
    const secs = seconds % 60;
    
    if (hrs > 0) {
      return `${hrs}:${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
    }
    return `${mins}:${secs.toString().padStart(2, '0')}`;
  };

  const toggleVoice = () => {
    if (!voiceEnabled) {
      setVoiceEnabled(true);
      if (recipe?.steps?.[currentStep]) {
        speakStep(recipe.steps[currentStep].instruction);
      }
    } else {
      setVoiceEnabled(false);
      window.speechSynthesis?.cancel();
      setIsSpeaking(false);
    }
  };

  const resetTimer = () => {
    setTimerActive(false);
    setTimerSeconds(initialTimerSeconds);
  };

  if (loading) {
    return (
      <div className="fixed inset-0 bg-[#1A1A1A] flex items-center justify-center">
        <div className="animate-spin w-12 h-12 border-4 border-white border-t-transparent rounded-full" />
      </div>
    );
  }

  if (!recipe) return null;

  const step = recipe.steps?.[currentStep];
  const progress = ((currentStep + 1) / recipe.total_steps) * 100;

  return (
    <div className="fixed inset-0 bg-[#1A1A1A] text-white flex flex-col overflow-hidden z-50" data-testid="cook-mode">
      {/* Header */}
      <header className="flex items-center justify-between p-4 bg-black/30 safe-area-top">
        <Button
          variant="ghost"
          size="icon"
          onClick={() => navigate(`/recipes/${recipeId}`)}
          className="text-white hover:bg-white/10"
          data-testid="exit-cook-mode"
        >
          <X className="w-6 h-6" />
        </Button>
        
        <div className="text-center flex-1 mx-4">
          <h1 className="font-semibold text-lg line-clamp-1">{recipe.title}</h1>
          <p className="text-sm text-white/60">Step {currentStep + 1} of {recipe.total_steps}</p>
        </div>
        
        <div className="flex gap-2">
          <Button
            variant="ghost"
            size="icon"
            onClick={() => setShowIngredients(!showIngredients)}
            className="text-white hover:bg-white/10"
            data-testid="toggle-ingredients"
          >
            <ListOrdered className="w-5 h-5" />
          </Button>
          <Button
            variant="ghost"
            size="icon"
            onClick={toggleVoice}
            className={`text-white hover:bg-white/10 ${voiceEnabled ? 'bg-white/20' : ''}`}
            data-testid="toggle-voice"
          >
            {voiceEnabled ? <Volume2 className="w-5 h-5" /> : <VolumeX className="w-5 h-5" />}
          </Button>
        </div>
      </header>

      {/* Progress Bar */}
      <Progress value={progress} className="h-1 rounded-none bg-white/20" />

      {/* Main Content */}
      <main className="flex-1 flex flex-col items-center justify-center p-6 overflow-auto">
        {showIngredients ? (
          // Ingredients Panel
          <Card className="w-full max-w-2xl bg-white/10 border-white/20" data-testid="ingredients-panel">
            <CardContent className="p-6">
              <h2 className="text-xl font-semibold mb-4 flex items-center gap-2">
                <Utensils className="w-5 h-5" />
                Ingredients
              </h2>
              <ul className="space-y-3">
                {recipe.ingredients.map((ing, index) => (
                  <li key={index} className="flex items-center gap-3 text-lg">
                    <Check className="w-5 h-5 text-green-400 flex-shrink-0" />
                    <span>{ing.quantity} {ing.unit} {ing.ingredient_name}</span>
                  </li>
                ))}
              </ul>
            </CardContent>
          </Card>
        ) : (
          // Step Display
          <>
            <div className="text-center mb-8">
              <Badge className="mb-4 bg-white/20 text-white text-sm px-4 py-1">
                Step {currentStep + 1}
              </Badge>
              <p 
                className="text-2xl md:text-3xl lg:text-4xl font-medium leading-relaxed max-w-3xl"
                style={{ lineHeight: '1.6' }}
                data-testid="step-instruction"
              >
                {step?.instruction}
              </p>
            </div>

            {/* Timer */}
            {initialTimerSeconds > 0 && (
              <Card className="w-full max-w-md bg-white/10 border-white/20 mb-6" data-testid="timer-card">
                <CardContent className="p-6 text-center">
                  <div className="text-5xl md:text-6xl font-mono font-bold mb-4" data-testid="timer-display">
                    {formatTime(timerSeconds)}
                  </div>
                  <div className="flex justify-center gap-4">
                    <Button
                      size="lg"
                      onClick={() => setTimerActive(!timerActive)}
                      className={`rounded-full w-14 h-14 ${timerActive ? 'bg-red-500 hover:bg-red-600' : 'bg-green-500 hover:bg-green-600'}`}
                      data-testid="timer-toggle"
                    >
                      {timerActive ? <Pause className="w-6 h-6" /> : <Play className="w-6 h-6" />}
                    </Button>
                    <Button
                      size="lg"
                      variant="outline"
                      onClick={resetTimer}
                      className="rounded-full w-14 h-14 border-white/30 text-white hover:bg-white/10"
                      data-testid="timer-reset"
                    >
                      <RotateCcw className="w-6 h-6" />
                    </Button>
                  </div>
                </CardContent>
              </Card>
            )}

            {/* Voice indicator */}
            {isSpeaking && (
              <div className="flex items-center gap-2 text-white/60">
                <Volume2 className="w-5 h-5 animate-pulse" />
                <span>Speaking...</span>
              </div>
            )}
          </>
        )}
      </main>

      {/* Navigation */}
      <footer className="p-4 bg-black/30 safe-area-bottom">
        <div className="flex items-center justify-between max-w-3xl mx-auto">
          <Button
            size="lg"
            variant="outline"
            onClick={() => goToStep(currentStep - 1)}
            disabled={currentStep === 0}
            className="rounded-full border-white/30 text-white hover:bg-white/10 disabled:opacity-30"
            data-testid="prev-step"
          >
            <ChevronLeft className="w-6 h-6 mr-2" />
            Previous
          </Button>
          
          <div className="flex gap-1">
            {recipe.steps?.map((_, index) => (
              <button
                key={index}
                onClick={() => goToStep(index)}
                className={`w-2 h-2 rounded-full transition-all ${
                  index === currentStep ? 'bg-white w-6' : 'bg-white/30'
                }`}
                data-testid={`step-dot-${index}`}
              />
            ))}
          </div>
          
          {currentStep < recipe.total_steps - 1 ? (
            <Button
              size="lg"
              onClick={() => goToStep(currentStep + 1)}
              className="rounded-full bg-[#4A6C47] hover:bg-[#3A5538]"
              data-testid="next-step"
            >
              Next
              <ChevronRight className="w-6 h-6 ml-2" />
            </Button>
          ) : (
            <Button
              size="lg"
              onClick={() => {
                toast.success('Recipe complete! Great job!');
                navigate(`/recipes/${recipeId}`);
              }}
              className="rounded-full bg-green-500 hover:bg-green-600"
              data-testid="finish-cooking"
            >
              <Check className="w-6 h-6 mr-2" />
              Done!
            </Button>
          )}
        </div>
      </footer>
    </div>
  );
};

export default CookMode;
