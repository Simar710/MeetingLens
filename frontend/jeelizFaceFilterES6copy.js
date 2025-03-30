export function initFaceFilter(canvas, onCoefficientsUpdate) {
    JEELIZFACEFILTER.init({
        canvasId: canvas.id,
        NNCpath: 'https://cdn.jsdelivr.net/npm/jeelizFaceFilter/dist/NNC.json', // Neural network model path
        callbackReady: (errCode) => {
            if (errCode) {
                console.error('Jeeliz FaceFilter initialization failed:', errCode);
                return;
            }
            console.log('Jeeliz FaceFilter initialized successfully.');
        },
        callbackTrack: (detectState) => {
            if (detectState.detected > 0.6) {
                const coefficients = detectState.expressions;
                onCoefficientsUpdate(coefficients);
            }
        },
    });
}
