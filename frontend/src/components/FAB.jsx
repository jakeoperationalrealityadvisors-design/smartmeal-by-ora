import { useState } from 'react';
import { Button } from './ui/button';
import { Plus, X } from 'lucide-react';

/**
 * Floating Action Button (Ball Button) Component
 * Large 56px circular buttons for primary actions
 */
export const FAB = ({ 
  icon: Icon, 
  onClick, 
  label,
  variant = 'primary',
  className = '',
  'data-testid': testId
}) => {
  const variants = {
    primary: 'bg-[#4A6C47] hover:bg-[#3A5538] text-white shadow-lg hover:shadow-xl',
    secondary: 'bg-[#E67E22] hover:bg-[#D35400] text-white shadow-lg hover:shadow-xl',
    smartshop: 'bg-gradient-to-r from-green-500 to-teal-500 hover:from-green-600 hover:to-teal-600 text-white shadow-lg hover:shadow-xl',
    outline: 'bg-white border-2 border-[#4A6C47] text-[#4A6C47] hover:bg-[#4A6C47] hover:text-white shadow-lg hover:shadow-xl'
  };

  return (
    <Button
      onClick={onClick}
      className={`
        fixed bottom-24 md:bottom-8 right-4 md:right-8 z-40
        w-14 h-14 rounded-full p-0
        transition-all duration-300 transform hover:scale-110
        ${variants[variant]}
        ${className}
      `}
      data-testid={testId}
    >
      <Icon className="w-6 h-6" />
      {label && (
        <span className="sr-only">{label}</span>
      )}
    </Button>
  );
};

/**
 * Expandable FAB with multiple actions
 */
export const FABMenu = ({ 
  actions = [],
  mainIcon: MainIcon = Plus,
  'data-testid': testId
}) => {
  const [isOpen, setIsOpen] = useState(false);

  return (
    <div className="fixed bottom-24 md:bottom-8 right-4 md:right-8 z-40" data-testid={testId}>
      {/* Action buttons */}
      <div className={`
        flex flex-col-reverse gap-3 mb-3
        transition-all duration-300
        ${isOpen ? 'opacity-100 translate-y-0' : 'opacity-0 translate-y-4 pointer-events-none'}
      `}>
        {actions.map((action, index) => {
          const Icon = action.icon;
          return (
            <div key={index} className="flex items-center gap-2 justify-end">
              {action.label && (
                <span className="bg-black/75 text-white text-sm px-3 py-1 rounded-lg whitespace-nowrap">
                  {action.label}
                </span>
              )}
              <Button
                onClick={() => {
                  action.onClick?.();
                  setIsOpen(false);
                }}
                className={`
                  w-12 h-12 rounded-full p-0 shadow-lg
                  ${action.variant === 'secondary' 
                    ? 'bg-[#E67E22] hover:bg-[#D35400]' 
                    : 'bg-[#4A6C47] hover:bg-[#3A5538]'
                  } text-white
                  transition-all duration-300 transform hover:scale-110
                `}
                data-testid={action.testId}
              >
                <Icon className="w-5 h-5" />
              </Button>
            </div>
          );
        })}
      </div>

      {/* Main FAB */}
      <Button
        onClick={() => setIsOpen(!isOpen)}
        className={`
          w-14 h-14 rounded-full p-0
          bg-[#4A6C47] hover:bg-[#3A5538] text-white
          shadow-lg hover:shadow-xl
          transition-all duration-300 transform hover:scale-110
          ${isOpen ? 'rotate-45' : 'rotate-0'}
        `}
        data-testid="fab-main-toggle"
      >
        {isOpen ? <X className="w-6 h-6" /> : <MainIcon className="w-6 h-6" />}
      </Button>
    </div>
  );
};

/**
 * Large prominent CTA button (not floating)
 */
export const BallButton = ({
  icon: Icon,
  label,
  onClick,
  variant = 'primary',
  size = 'default',
  className = '',
  'data-testid': testId
}) => {
  const variants = {
    primary: 'bg-[#4A6C47] hover:bg-[#3A5538] text-white',
    secondary: 'bg-[#E67E22] hover:bg-[#D35400] text-white',
    smartshop: 'bg-gradient-to-r from-green-500 to-teal-500 hover:from-green-600 hover:to-teal-600 text-white',
    cooking: 'bg-gradient-to-r from-orange-500 to-red-500 hover:from-orange-600 hover:to-red-600 text-white',
    outline: 'bg-white border-2 border-[#4A6C47] text-[#4A6C47] hover:bg-[#4A6C47] hover:text-white'
  };

  const sizes = {
    default: 'w-14 h-14',
    lg: 'w-16 h-16',
    xl: 'w-20 h-20'
  };

  return (
    <button
      onClick={onClick}
      className={`
        ${sizes[size]} rounded-full p-0
        flex flex-col items-center justify-center gap-1
        shadow-lg hover:shadow-xl
        transition-all duration-300 transform hover:scale-110 active:scale-95
        ${variants[variant]}
        ${className}
      `}
      data-testid={testId}
    >
      <Icon className={size === 'xl' ? 'w-8 h-8' : 'w-6 h-6'} />
      {label && size === 'xl' && (
        <span className="text-xs font-medium">{label}</span>
      )}
    </button>
  );
};

export default FAB;
