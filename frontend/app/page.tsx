'use client'

import { useState } from 'react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Sprout, Beaker, Leaf } from 'lucide-react'
import CropRecommendation from '@/components/CropRecommendation'
import FertilizerRecommendation from '@/components/FertilizerRecommendation'

type ActiveTab = 'home' | 'crop' | 'fertilizer'

export default function Home() {
  const [activeTab, setActiveTab] = useState<ActiveTab>('home')

  const renderContent = () => {
    switch (activeTab) {
      case 'crop':
        return <CropRecommendation onBack={() => setActiveTab('home')} />
      case 'fertilizer':
        return <FertilizerRecommendation onBack={() => setActiveTab('home')} />
      default:
        return (
          <div className="container mx-auto px-4 py-8">
            <div className="text-center mb-12">
              <div className="flex justify-center mb-6">
                <Leaf className="h-16 w-16 text-green-600" />
              </div>
              <h1 className="text-4xl font-bold text-gray-900 mb-4">
                🌱 Smart Agriculture Assistant
              </h1>
              <p className="text-xl text-gray-600 max-w-2xl mx-auto">
                AI-powered recommendations for optimal crop selection and fertilizer usage
                based on soil conditions and environmental factors.
              </p>
            </div>

            <div className="grid md:grid-cols-2 gap-8 max-w-4xl mx-auto">
              <Card className="hover:shadow-lg transition-shadow cursor-pointer" 
                    onClick={() => setActiveTab('crop')}>
                <CardHeader className="text-center">
                  <div className="flex justify-center mb-4">
                    <Sprout className="h-12 w-12 text-green-600" />
                  </div>
                  <CardTitle className="text-2xl">🌾 Crop Recommendation</CardTitle>
                  <CardDescription>
                    Get personalized crop suggestions based on soil nutrients, 
                    climate conditions, and environmental factors.
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  <Button className="w-full" size="lg">
                    Start Crop Analysis
                  </Button>
                </CardContent>
              </Card>

              <Card className="hover:shadow-lg transition-shadow cursor-pointer" 
                    onClick={() => setActiveTab('fertilizer')}>
                <CardHeader className="text-center">
                  <div className="flex justify-center mb-4">
                    <Beaker className="h-12 w-12 text-blue-600" />
                  </div>
                  <CardTitle className="text-2xl">🧪 Fertilizer Recommendation</CardTitle>
                  <CardDescription>
                    Discover the optimal fertilizer for your specific crop type, 
                    soil conditions, and nutrient requirements.
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  <Button className="w-full" size="lg" variant="outline">
                    Start Fertilizer Analysis
                  </Button>
                </CardContent>
              </Card>
            </div>

            <div className="text-center mt-16 pt-8 border-t border-gray-200">
              <p className="text-gray-600 mb-2">Guided Under Prof. Vijay Rathod</p>
              <p className="text-gray-800 font-medium">
                🚀 Developed by AIML-B Group 8 | Smart Agriculture Assistant
              </p>
            </div>
          </div>
        )
    }
  }

  return (
    <div className="min-h-screen">
      {renderContent()}
    </div>
  )
}
