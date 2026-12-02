'use client';
import {buildingRequirements,occupancyRequirements,additionalBuildingRequirements,type Requirement} from '../lib/permit-requirements';
import {imageUploadAccept} from '../lib/upload-format';
import {mergeRequirementFiles} from '../lib/document-copy-limit';
import {useEffect,useState} from 'react';
import {X} from 'lucide-react';
import './pre-application-requirements.css';

export function RequirementFilePicker({kind,label,files,maxFiles,onFileChange}:{kind:string;label:string;files:File[];maxFiles:number;onFileChange:(kind:string,files:File[],added?:File[])=>void|Promise<void>}){
 const [previews,setPreviews]=useState<string[]>([]);
 const [error,setError]=useState('');
 const [saving,setSaving]=useState(false);
 const full=files.length>=maxFiles;
 useEffect(()=>{setError('');},[files]);
 useEffect(()=>{const urls=files.map(file=>URL.createObjectURL(file));setPreviews(urls);return()=>urls.forEach(url=>URL.revokeObjectURL(url));},[files]);
 async function saveFiles(next:File[]){setSaving(true);setError('');try{await onFileChange(kind,next);}catch(reason){setError(reason instanceof Error?reason.message:'Unable to save pictures.');}finally{setSaving(false);}}
 function addFiles(selected:File[]){try{const combined=mergeRequirementFiles(files,selected,maxFiles);void saveFilesWithAdded(combined,selected);}catch(reason){setError(reason instanceof Error?reason.message:'Unable to select pictures.');}}
 async function saveFilesWithAdded(next:File[],added:File[]){setSaving(true);setError('');try{await onFileChange(kind,next,added);}catch(reason){setError(reason instanceof Error?reason.message:'Unable to check pictures.');}finally{setSaving(false);}}
 return <div className="pre-requirement-upload">{files.length>0&&<div className="pre-requirement-previews">{files.map((file,index)=><div className="pre-requirement-preview" key={`${file.name}-${file.lastModified}-${index}`}>{previews[index]&&<img src={previews[index]} alt={`${label}, image ${index+1}`}/>}<button type="button" className="pre-requirement-remove-image" disabled={saving} aria-label={`Remove image ${index+1} for ${label}`} title="Remove image" onClick={()=>void saveFiles(files.filter((_,fileIndex)=>fileIndex!==index))}><X size={16}/></button></div>)}</div>}<div className="pre-requirement-upload-actions"><label className={`pre-requirement-change${full?' is-full':''}`}>{saving?'Checking picture...':full?'Limit reached':'Choose Pictures'}<input disabled={full||saving} key={files.map(file=>`${file.name}-${file.lastModified}`).join('|')} aria-label={`Choose images for ${label}`} type="file" multiple accept={imageUploadAccept} onChange={event=>{const selected=Array.from(event.currentTarget.files||[]);event.currentTarget.value="";addFiles(selected);}}/></label><span aria-live="polite">{files.length} of {maxFiles} images selected</span></div>{error&&<p className="notice error pre-requirement-scan-error" role="alert">{error}</p>}{full&&<p className="requirements-note">Maximum {maxFiles} pictures selected. Remove an image to choose a replacement.</p>}</div>;
}

export default function PreApplicationRequirements({permitType,files,onFileChange}:{permitType:'Building Permit'|'Occupancy Permit';files:Record<string,File[]>;onFileChange:(kind:string,files:File[])=>void|Promise<void>}){
 const occupancy=permitType==='Occupancy Permit';
 const required=occupancy?occupancyRequirements:buildingRequirements;
 const missing=required.reduce((total,item)=>item.kind&&!item.optional?total+Math.max(0,(Number(item.copies.match(/^\d+/)?.[0])||1)-(files[item.kind]?.length||0)):total,0);
 function list(items:Requirement[]){return <ul>{items.map(item=>{const maxFiles=Number(item.copies.match(/^\d+/)?.[0])||1;const photoGuide=item.kind==='Building Plans (Architectural/Civil)'?'Upload clear photos of the architectural plans here. Include the front view, both side views, and the rear/back view; make sure each page is readable.':item.kind==='Completed Structure Pictures'?'Upload separate clear photos showing the completed building from the front, both sides, and the rear/back.':'';return <li key={item.label}><div><strong>{item.label}</strong><span>{item.copies}</span>{photoGuide&&<small className="pre-requirement-photo-guide">{photoGuide}</small>}{item.kind?<RequirementFilePicker kind={item.kind} label={item.label} files={files[item.kind]||[]} maxFiles={maxFiles} onFileChange={onFileChange}/>:<small>Physical requirement; arrange with the office.</small>}</div></li>;})}</ul>;}
 return <section className="supporting-checklist"><header><div>{!occupancy&&<h3>Building Permit supporting requirements</h3>}<p>Based on the checklist supplied by the Office of the Building Official, Magallanes.</p></div></header>{list(required)}{!occupancy&&<><h4>Additional requirements, where applicable</h4>{list(additionalBuildingRequirements)}<p className="requirements-note">For lot ownership documents: photocopies only; bring originals for authentication. Prepare the documents that apply to your ownership arrangement.</p></>}{missing>0&&<p className="pre-requirement-pending" role="status">Choose the remaining {missing} required document picture{missing===1?'':'s'} to continue.</p>}<p className="requirements-note">Each selected picture is checked immediately for a visible seal or stamp. Pictures with no detected mark or an unclear result will show an error and will not be added. The accepted pictures are uploaded when you submit the application. Physical copies, signatures, notarization and actual inspection remain as described in the office checklist.</p></section>;
}
