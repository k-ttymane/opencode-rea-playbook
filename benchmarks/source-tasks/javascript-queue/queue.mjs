// Synthetic source-debugging fixture; intentional asynchronous ordering defect.
export async function processSequentially(items, processItem) {
  const results = [];
  items.forEach(async item => {
    results.push(await processItem(item));
  });
  return results;
}
