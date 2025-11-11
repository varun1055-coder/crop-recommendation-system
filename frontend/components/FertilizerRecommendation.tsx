'use client'

import { useState, useEffect } from 'react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Select } from '@/components/ui/select'
import { ArrowLeft, Beaker, Loader2 } from 'lucide-react'

interface FertilizerRecommendationProps {
  onBack: () => void
}

interface FertilizerFormData {
  soil_type: string
  crop_type: string
  temperature: number
  humidity: number
  moisture: number
  nitrogen: number
  phosphorus: number
  potassium: number
  algorithm: string
}

interface PredictionResult {
  prediction: string
  algorithm_used: string
}

interface OptionsData {
  soil_types: string[]
  crop_types: string[]
  algorithms: string[]
}

export default function FertilizerRecommendation({ onBack }: FertilizerRecommendationProps) {
  const [formData, setFormData] = useState<FertilizerFormData>({
    soil_type: '',
    crop_type: '',
    temperature: 0,
    humidity: 0,
    moisture: 0,
    nitrogen: 0,
    phosphorus: 0,
    potassium: 0,
    algorithm: 'Random Forest'
  })
  
  const [options, setOptions] = useState<OptionsData | null>(null)
  const [result, setResult] = useState<PredictionResult | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    fetchOptions()
  }, [])

  const fetchOptions = async () => {
    try {
      const response = await fetch('http://localhost:8000/options')
      if (response.ok) {
        const data: OptionsData = await response.json()
        setOptions(data)
        // Set default values
        if (data.soil_types.length > 0) {
          setFormData(prev => ({ ...prev, soil_type: data.soil_types[0] }))
        }
        if (data.crop_types.length > 0) {
          setFormData(prev => ({ ...prev, crop_type: data.crop_types[0] }))
        }
      }
    } catch (err) {
      console.error('Failed to fetch options:', err)
    }
  }

  const handleInputChange = (field: keyof FertilizerFormData, value: string | number) => {
    setFormData(prev => ({
      ...prev,
      [field]: typeof value === 'string' && field !== 'soil_type' && field !== 'crop_type' && field !== 'algorithm' 
        ? parseFloat(value) || 0 
        : value
    }))
    // Clear previous results when form changes
    if (result) {
      setResult(null)
      setError(null)
    }
  }

  const makePrediction = async () => {
    setLoading(true)
    setError(null)
    setResult(null)

    try {
      console.log('Making fertilizer prediction with data:', formData)
      const response = await fetch('http://localhost:8000/predict/fertilizer', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(formData)
      })

      if (!response.ok) {
        const errorText = await response.text()
        throw new Error(`Failed to get prediction: ${errorText}`)
      }

      const data: PredictionResult = await response.json()
      console.log('Fertilizer prediction result:', data)
      setResult(data)
    } catch (err) {
      console.error('Fertilizer prediction error:', err)
      setError(err instanceof Error ? err.message : 'An error occurred')
    } finally {
      setLoading(false)
    }
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    await makePrediction()
  }

  const handleAlgorithmChange = async (newAlgorithm: string) => {
    setFormData(prev => ({ ...prev, algorithm: newAlgorithm }))
    // If we have form data filled, automatically re-predict with new algorithm
    if (formData.soil_type && formData.crop_type && (formData.nitrogen > 0 || formData.phosphorus > 0 || formData.potassium > 0)) {
      setTimeout(() => makePrediction(), 100) // Small delay to ensure state update
    }
  }

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="max-w-4xl mx-auto">
        <div className="flex items-center mb-8">
          <Button variant="ghost" onClick={onBack} className="mr-4">
            <ArrowLeft className="h-4 w-4 mr-2" />
            Back
          </Button>
          <div className="flex items-center">
            <Beaker className="h-8 w-8 text-blue-600 mr-3" />
            <h1 className="text-3xl font-bold text-gray-900">🧪 Fertilizer Recommendation</h1>
          </div>
        </div>

        <div className="grid lg:grid-cols-2 gap-8">
          <Card>
            <CardHeader>
              <CardTitle>Crop & Soil Information</CardTitle>
              <CardDescription>
                Select your crop type, soil conditions, and nutrient levels
              </CardDescription>
            </CardHeader>
            <CardContent>
              <form onSubmit={handleSubmit} className="space-y-6">
                <div className="grid grid-cols-2 gap-4">
                  <div className="space-y-2">
                    <Label htmlFor="soil_type">Soil Type</Label>
                    <Select
                      id="soil_type"
                      value={formData.soil_type}
                      onChange={(e) => handleInputChange('soil_type', e.target.value)}
                      required
                    >
                      {options?.soil_types.map((soil) => (
                        <option key={soil} value={soil}>{soil}</option>
                      ))}
                    </Select>
                  </div>
                  <div className="space-y-2">
                    <Label htmlFor="crop_type">Crop Type</Label>
                    <Select
                      id="crop_type"
                      value={formData.crop_type}
                      onChange={(e) => handleInputChange('crop_type', e.target.value)}
                      required
                    >
                      {options?.crop_types.map((crop) => (
                        <option key={crop} value={crop}>{crop}</option>
                      ))}
                    </Select>
                  </div>
                </div>

                <div className="grid grid-cols-2 gap-4">
                  <div className="space-y-2">
                    <Label htmlFor="temperature">Temperature (°C)</Label>
                    <Input
                      id="temperature"
                      type="number"
                      min="0"
                      max="50"
                      step="0.1"
                      value={formData.temperature}
                      onChange={(e) => handleInputChange('temperature', e.target.value)}
                      required
                    />
                  </div>
                  <div className="space-y-2">
                    <Label htmlFor="humidity">Humidity (%)</Label>
                    <Input
                      id="humidity"
                      type="number"
                      min="0"
                      max="100"
                      step="0.1"
                      value={formData.humidity}
                      onChange={(e) => handleInputChange('humidity', e.target.value)}
                      required
                    />
                  </div>
                </div>

                <div className="space-y-2">
                  <Label htmlFor="moisture">Moisture (%)</Label>
                  <Input
                    id="moisture"
                    type="number"
                    min="0"
                    max="100"
                    step="0.1"
                    value={formData.moisture}
                    onChange={(e) => handleInputChange('moisture', e.target.value)}
                    required
                  />
                </div>

                <div className="grid grid-cols-3 gap-4">
                  <div className="space-y-2">
                    <Label htmlFor="nitrogen">Nitrogen (N)</Label>
                    <Input
                      id="nitrogen"
                      type="number"
                      min="0"
                      max="300"
                      step="1"
                      value={formData.nitrogen}
                      onChange={(e) => handleInputChange('nitrogen', e.target.value)}
                      required
                    />
                  </div>
                  <div className="space-y-2">
                    <Label htmlFor="phosphorus">Phosphorus (P)</Label>
                    <Input
                      id="phosphorus"
                      type="number"
                      min="0"
                      max="300"
                      step="1"
                      value={formData.phosphorus}
                      onChange={(e) => handleInputChange('phosphorus', e.target.value)}
                      required
                    />
                  </div>
                  <div className="space-y-2">
                    <Label htmlFor="potassium">Potassium (K)</Label>
                    <Input
                      id="potassium"
                      type="number"
                      min="0"
                      max="300"
                      step="1"
                      value={formData.potassium}
                      onChange={(e) => handleInputChange('potassium', e.target.value)}
                      required
                    />
                  </div>
                </div>

                <div className="space-y-2">
                  <Label htmlFor="algorithm">Algorithm</Label>
                  <Select
                    id="algorithm"
                    value={formData.algorithm}
                    onChange={(e) => handleAlgorithmChange(e.target.value)}
                  >
                    <option value="Random Forest">Random Forest</option>
                    <option value="KNN">KNN</option>
                    <option value="XGBoost">XGBoost</option>
                  </Select>
                </div>

                <Button type="submit" className="w-full" size="lg" disabled={loading}>
                  {loading ? (
                    <>
                      <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                      Analyzing...
                    </>
                  ) : (
                    'Get Fertilizer Recommendation'
                  )}
                </Button>
              </form>
            </CardContent>
          </Card>

          <div className="space-y-6">
            {error && (
              <Card className="border-red-200 bg-red-50">
                <CardContent className="pt-6">
                  <p className="text-red-600">❌ {error}</p>
                </CardContent>
              </Card>
            )}

            {result && (
              <Card className="border-blue-200 bg-blue-50">
                <CardHeader>
                  <CardTitle className="text-blue-800">🧪 Recommended Fertilizer</CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="text-center">
                    <p className="text-3xl font-bold text-blue-700 mb-2">
                      {result.prediction}
                    </p>
                    <p className="text-sm text-blue-600">
                      Algorithm used: {result.algorithm_used}
                    </p>
                  </div>
                </CardContent>
              </Card>
            )}

            <Card>
              <CardHeader>
                <CardTitle>How it works</CardTitle>
              </CardHeader>
              <CardContent className="space-y-3">
                <div className="flex items-start space-x-3">
                  <div className="w-6 h-6 bg-blue-100 rounded-full flex items-center justify-center flex-shrink-0 mt-0.5">
                    <span className="text-xs font-semibold text-blue-600">1</span>
                  </div>
                  <p className="text-sm text-gray-600">
                    Select your soil type and crop variety from our database
                  </p>
                </div>
                <div className="flex items-start space-x-3">
                  <div className="w-6 h-6 bg-blue-100 rounded-full flex items-center justify-center flex-shrink-0 mt-0.5">
                    <span className="text-xs font-semibold text-blue-600">2</span>
                  </div>
                  <p className="text-sm text-gray-600">
                    Input environmental conditions and current nutrient levels
                  </p>
                </div>
                <div className="flex items-start space-x-3">
                  <div className="w-6 h-6 bg-blue-100 rounded-full flex items-center justify-center flex-shrink-0 mt-0.5">
                    <span className="text-xs font-semibold text-blue-600">3</span>
                  </div>
                  <p className="text-sm text-gray-600">
                    Get AI-powered fertilizer recommendations for optimal growth
                  </p>
                </div>
              </CardContent>
            </Card>
          </div>
        </div>
      </div>
    </div>
  )
}
