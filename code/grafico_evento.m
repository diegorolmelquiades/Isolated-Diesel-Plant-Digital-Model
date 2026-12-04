function grafico_evento(t, w, fn, f_min, banda_Hz, arquivo)
% GRAFICO_EVENTO  Resposta de frequencia a um evento, com o limite de queda e a faixa de recuperacao da classe G2.
%   t, w      : tempo (s) e velocidade do rotor (pu), do scope (ScopeData)
%   fn        : frequencia nominal (Hz)                 [padrao: 60]
%   f_min     : limite de queda de frequencia (Hz)      [padrao: G2_f_min = 54,0]
%   banda_Hz  : faixa de recuperacao (Hz)               [padrao: G2_f_banda = 1,2]
%   arquivo   : nome do PNG a salvar (opcional)         [padrao: 'Cx_frequencia.png']
%
% Uso (depois da simulacao, no Command Window; NAO no InitFcn):
%   grafico_evento(ScopeData.time, ScopeData.signals.values, fn, G2_f_min, G2_f_banda, 'CX_frequencia.png')

if nargin < 3 || isempty(fn),       fn = 60.0; end
if nargin < 4 || isempty(f_min),    f_min = 54.0; end
if nargin < 5 || isempty(banda_Hz), banda_Hz = 1.2; end
if nargin < 6 || isempty(arquivo),  arquivo = 'C5_frequencia.png'; end

t = t(:);
f = fn * w(:);

figure; hold on; grid on
plot(t, f, 'LineWidth', 1.6);
yline(fn, ':k');                                   % frequencia nominal
yline(f_min, '--r');                               % limite de queda G2
yline(fn + banda_Hz, '-.b');                       % faixa de recuperacao (superior)
yline(fn - banda_Hz, '-.b');                       % faixa de recuperacao (inferior)
xlabel('Tempo (s)'); ylabel('Frequencia (Hz)'); xlim([0 max(t)]);
legend('Frequencia', 'Nominal (60 Hz)', 'Limite de queda G2 (54 Hz)', 'Faixa de recuperacao G2 (+-2 %)', ...
       'Location', 'southeast');
exportgraphics(gcf, arquivo, 'Resolution', 300);
fprintf('Grafico salvo em %s\n', arquivo);
end
