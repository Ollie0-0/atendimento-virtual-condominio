# chatbot.py - Lógica do atendente virtual

class CondominionAssistant:
    def __init__(self):
        self.user_state = {}
    
    def identify_user_type(self, message):
        """Identifica se é morador, prestador ou vendedor"""
        message_lower = message.lower()
        
        if any(word in message_lower for word in ['sou morador', 'moro', 'sou residente', 'apartamento']):
            return 'morador'
        elif any(word in message_lower for word in ['prestador', 'sou prestador', 'serviço', 'encanador', 'eletricista']):
            return 'prestador'
        elif any(word in message_lower for word in ['vendo', 'vou vender', 'produto', 'empresa']):
            return 'vendedor'
        else:
            return None
    
    def get_next_question(self, user_id, user_type, conversation_history):
        """Retorna a próxima pergunta baseada no tipo de usuário"""
        
        if user_type == 'morador':
            questions = [
                "Qual é o seu CPF?",
                "Qual é a sua torre?",
                "Qual é o número do seu apartamento?",
                "Como posso ajudá-lo? Qual é sua solicitação?"
            ]
        elif user_type == 'prestador':
            questions = [
                "Qual é o seu nome?",
                "Qual é seu CPF ou CNPJ?",
                "Qual é a unidade/torre?",
                "Qual serviço você oferece?",
                "Qual é a data disponível?"
            ]
        elif user_type == 'vendedor':
            questions = [
                "Qual é o nome da sua empresa?",
                "Qual é seu nome?",
                "Qual é o CNPJ da empresa?",
                "Qual produto você vende?"
            ]
        else:
            return "Desculpe, não entendi. Você é morador, prestador de serviço ou vendedor?"
        
        # Conta quantas perguntas já foram feitas
        num_answers = len([msg for msg in conversation_history if msg['role'] == 'user'])
        
        if num_answers < len(questions):
            return questions[num_answers]
        else:
            return "Obrigado pelas informações! Vou processar sua solicitação."
    
    def process_message(self, user_id, message, conversation_history):
        """Processa a mensagem do usuário"""
        
        # Se é a primeira mensagem, identifica o tipo
        if user_id not in self.user_state:
            user_type = self.identify_user_type(message)
            if user_type:
                self.user_state[user_id] = {'type': user_type, 'data': {}}
                response = f"Ótimo! Identifiquei que você é um {user_type}. 👍\n\n"
                response += self.get_next_question(user_id, user_type, conversation_history)
                return response
            else:
                return "Olá! 👋\n\nBem-vindo ao atendimento do condomínio!\n\nVocê é morador, prestador de serviço ou está aqui para oferecer algum produto?"
        else:
            # Continua a conversa
            user_type = self.user_state[user_id]['type']
            response = "Perfeito! Anotei isso. 📝\n\n"
            response += self.get_next_question(user_id, user_type, conversation_history + [{'role': 'user', 'content': message}])
            return response
