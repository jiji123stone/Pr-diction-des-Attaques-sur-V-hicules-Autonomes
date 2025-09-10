import { ArrowRight } from "lucide-react";
import { Link } from "react-router-dom";

const Index = () => {
  return (
    <div className="min-h-screen pt-16">
      {/* Hero Section */}
      <section className="py-20 bg-gradient-to-br from-primary/5 to-secondary/5 animate-fade-in">
        <div className="container mx-auto px-4">
          <div className="max-w-3xl mx-auto text-center">
            <h1 className="text-4xl md:text-5xl font-bold text-gray-900 mb-6">
              Machine Learning Predictions
            </h1>
            <p className="text-xl text-gray-600 mb-8">
              Advanced GPS spoofing detection and vehicle data prediction using
              state-of-the-art machine learning models.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <Link
                to="/gps-prediction"
                className="inline-flex items-center px-6 py-3 rounded-lg bg-primary text-white hover:bg-primary/90 transition-colors"
              >
                Try GPS Prediction
                <ArrowRight className="ml-2 h-5 w-5" />
              </Link>
              <Link
                to="/vehicle-prediction"
                className="inline-flex items-center px-6 py-3 rounded-lg bg-secondary text-white hover:bg-secondary/90 transition-colors"
              >
                Try Vehicle Prediction
                <ArrowRight className="ml-2 h-5 w-5" />
              </Link>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20">
        <div className="container mx-auto px-4">
          <div className="grid md:grid-cols-2 gap-8 max-w-5xl mx-auto">
            <div className="bg-white p-8 rounded-xl shadow-sm border animate-fade-in">
              <h2 className="text-2xl font-semibold mb-4 text-gray-900">
                GPS Spoofing Detection
              </h2>
              <p className="text-gray-600 mb-4">
                Our advanced machine learning model analyzes GPS data to detect
                potential spoofing attempts, ensuring the integrity of your
                location data.
              </p>
              <ul className="space-y-2 text-gray-600 mb-6">
                <li>• Real-time detection capabilities</li>
                <li>• High accuracy predictions</li>
                <li>• Multiple data point analysis</li>
              </ul>
              <Link
                to="/gps-prediction"
                className="text-primary hover:text-primary/80 font-medium inline-flex items-center"
              >
                Learn More
                <ArrowRight className="ml-2 h-4 w-4" />
              </Link>
            </div>

            <div className="bg-white p-8 rounded-xl shadow-sm border animate-fade-in">
              <h2 className="text-2xl font-semibold mb-4 text-gray-900">
                Vehicle Data Prediction
              </h2>
              <p className="text-gray-600 mb-4">
                Predict vehicle behavior and performance using our sophisticated
                machine learning model trained on extensive vehicle datasets.
              </p>
              <ul className="space-y-2 text-gray-600 mb-6">
                <li>• Performance analysis</li>
                <li>• Behavior prediction</li>
                <li>• Real-time monitoring</li>
              </ul>
              <Link
                to="/vehicle-prediction"
                className="text-primary hover:text-primary/80 font-medium inline-flex items-center"
              >
                Learn More
                <ArrowRight className="ml-2 h-4 w-4" />
              </Link>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
};

export default Index;