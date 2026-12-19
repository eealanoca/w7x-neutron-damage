// Geant4 finite planar slab. Independent sequential jobs.
#include "G4RunManager.hh"
#include "G4VUserDetectorConstruction.hh"
#include "G4VUserPrimaryGeneratorAction.hh"
#include "G4UserEventAction.hh"
#include "G4UserSteppingAction.hh"
#include "G4ParticleGun.hh"
#include "G4Neutron.hh"
#include "G4SystemOfUnits.hh"
#include "G4Box.hh"
#include "G4NistManager.hh"
#include "G4PVPlacement.hh"
#include "G4LogicalVolume.hh"
#include "G4HadronicProcessType.hh"
#include "FTFP_BERT_HP.hh"
#include "Randomize.hh"
#include <array>
#include <fstream>
#include <iomanip>
#include <sstream>
#include <cmath>
using namespace CLHEP;
constexpr int nLayers=6;
const double widths[nLayers]={2,3,4,5,40,30};
const char* names[nLayers]={"W","Cu","Water","Fe","Li2O","Shield"};
struct Geometry: G4VUserDetectorConstruction {
 G4VPhysicalVolume* Construct() override {
  auto nm=G4NistManager::Instance();
  auto vol=new G4LogicalVolume(new G4Box("Vacuum",150*mm,150*mm,150*mm),nm->FindOrBuildMaterial("G4_Galactic"),"world");
  auto world=new G4PVPlacement(nullptr,{},vol,"world",nullptr,false,99,true);
  auto oxide=new G4Material("Li2O",2.01*g/cm3,2);
  oxide->AddElement(nm->FindOrBuildElement("Li"),2);
  oxide->AddElement(nm->FindOrBuildElement("O"),1);
  const char* mat[nLayers]={"G4_W","G4_Cu","G4_WATER","G4_Fe","","G4_Fe"};
  double z=0;
  for(int i=0;i<nLayers;++i){
   auto m=i==4? oxide:nm->FindOrBuildMaterial(mat[i]);
   auto lv=new G4LogicalVolume(new G4Box(names[i],50*mm,50*mm,widths[i]*mm/2),m,names[i]);
   new G4PVPlacement(nullptr,{0,0,(z+widths[i]/2)*mm},lv,names[i],vol,false,i,true);
   G4cout<<"LAYER "<<i<<" "<<names[i]<<" "<<m->GetDensity()/(g/cm3)<<" g/cm3 "<<m->GetTotNbOfAtomsPerVolume()*cm3<<" atoms/cm3"<<G4endl;
   z+=widths[i];
  }
  return world;
 }
};
struct Source: G4VUserPrimaryGeneratorAction {
 G4ParticleGun gun{1};
 std::string filename;
 explicit Source(std::string path):filename(path+"incident.state"){
  gun.SetParticleDefinition(G4Neutron::Definition());
  gun.SetParticleEnergy(14.1*MeV);
  gun.SetParticleMomentumDirection({0,0,1});
 }
 void GeneratePrimaries(G4Event* evt) override {
  if(evt->GetEventID()==17335){std::ofstream state(filename);G4Random::saveFullState(state);}
  const auto x=(G4UniformRand()-.5)*100*mm;
  const auto y=(G4UniformRand()-.5)*100*mm;
  gun.SetParticlePosition({x,y,-1*mm});
  gun.GeneratePrimaryVertex(evt);
 }
};
struct Event: G4UserEventAction {
 int id=0,offset,first=-1,proc=0;
 bool save=false;
 std::array<double,nLayers> ed{};
 std::array<int,nLayers> proton{},alpha{},trit{},gamma{};
 std::ostringstream trace;
 std::ofstream hist,coll,paths;
 Event(std::string p,int base):offset(base),hist(p+"events.csv"),coll(p+"w.csv"),paths(p+"tracks.csv"){
  hist<<"id,first_layer,first_process";
  for(auto name:names)hist<<","<<name<<"_MeV,"<<name<<"_p,"<<name<<"_alpha,"<<name<<"_t,"<<name<<"_gamma";
  hist<<"\n"<<std::setprecision(9);
  coll<<"id,track,first,process,x_mm,y_mm,z_mm,En_MeV,outgoing_MeV,Z,A,T_eV,ux,uy,uz,p,alpha,t,gamma,nsec,origin\n"<<std::setprecision(12);
  paths<<"id,track,parent,layer,x0,y0,z0,x1,y1,z1,E_MeV,t_ns,process\n";
 }
 void BeginOfEventAction(const G4Event* evt) override {
  id=offset+evt->GetEventID(); first=-1;proc=0;save=(id<200);
  ed.fill(0); proton.fill(0); alpha.fill(0); trit.fill(0); gamma.fill(0);
  trace.str("");trace.clear();
 }
 void EndOfEventAction(const G4Event*) override {
  hist<<id<<","<<first<<","<<proc;
  for(int i=0;i<nLayers;++i)hist<<","<<ed[i]<<","<<proton[i]<<","<<alpha[i]<<","<<trit[i]<<","<<gamma[i];
  hist<<"\n";if(save)paths<<trace.str();
 }
};
struct Steps: G4UserSteppingAction {
 Event& e;
 Steps(Event& a):e(a){}
 void UserSteppingAction(const G4Step* s) override {
  auto a=s->GetPreStepPoint(), b=s->GetPostStepPoint();
  auto track=s->GetTrack();
  const int i=a->GetTouchableHandle()->GetCopyNumber();
  if(i<0 || i>=nLayers || b->GetGlobalTime()>10*microsecond) return;
  e.ed[i]+=s->GetTotalEnergyDeposit()/MeV;
  if(track->GetDefinition()!=G4Neutron::Definition())return;
  auto pr=b->GetProcessDefinedStep();
  int p=pr && pr->GetProcessType()==fHadronic?pr->GetProcessSubType():0;
  const auto pos=b->GetPosition()/mm, start=a->GetPosition()/mm;
  const auto En=a->GetKineticEnergy()/MeV;
  int tr=track->GetTrackID();
  if(e.save||e.first<0){
    e.trace<<e.id<<","<<tr<<","<<track->GetParentID()<<","<<i<<","<<start.x()<<","<<start.y()<<","<<start.z()<<","<<pos.x()<<","<<pos.y()<<","<<pos.z()<<","<<En<<","<<b->GetGlobalTime()/ns<<","<<p<<"\n";
  }
  if(!p)return;
  bool first=tr==1 && e.first<0;
  if(first){e.first=i;e.proc=p;}
  int prot=0,al=0,ti=0,ga=0,ns2=0,Z=0,A=0;
  double T=0;
  G4ThreeVector dir;
  const char* origin="none";
  for(auto sec:*s->GetSecondaryInCurrentStep()){
    auto d=sec->GetDefinition();
    const auto pdg=d->GetPDGEncoding();
    prot+=pdg==2212; al+=pdg==1000020040;ti+=pdg==1000010030; ga+=pdg==22;ns2+=pdg==2112;
    if(d->GetAtomicNumber()>10 && d->GetAtomicMass()>A){
      Z=d->GetAtomicNumber();A=d->GetAtomicMass();
      T=sec->GetKineticEnergy()/eV;dir=sec->GetMomentumDirection();origin="ion";
    }
  }
  e.proton[i]+=prot;e.alpha[i]+=al;e.trit[i]+=ti;e.gamma[i]+=ga;
  if(i!=0)return;
  // Below the ion production cut an elastic recoil can be deposited locally.
  if(!A && p==fHadronElastic){
    T=std::max(0.,(a->GetKineticEnergy()-b->GetKineticEnergy())/eV);
    dir=(a->GetMomentum()-b->GetMomentum()).unit(); Z=74;origin="balance";
  }
  if(first && p==fHadronElastic && T>1500 && T<2500)e.save=true;
  e.coll<<e.id<<","<<tr<<","<<first<<","<<p<<","<<pos.x()<<","<<pos.y()<<","<<pos.z()<<","<<En<<","<<b->GetKineticEnergy()/MeV<<","<<Z<<","<<A<<","<<T<<","<<dir.x()<<","<<dir.y()<<","<<dir.z()<<","<<prot<<","<<al<<","<<ti<<","<<ga<<","<<ns2<<","<<origin<<"\n";
 }
};
int main(int argc,char** argv){
 if(argc!=5)return 1;
 auto rm=new G4RunManager;
 G4Random::setTheSeed(std::stol(argv[3]));
 rm->SetUserInitialization(new Geometry);
 auto physics=new FTFP_BERT_HP(0);
 physics->SetDefaultCutValue(0.01*mm);
 rm->SetUserInitialization(physics);
 rm->SetUserAction(new Source(argv[1]));
 auto evt=new Event(argv[1],std::stoi(argv[4]));
 rm->SetUserAction(evt);rm->SetUserAction(new Steps(*evt));
 rm->Initialize();rm->SetPrintProgress(5000);
 rm->BeamOn(std::stoi(argv[2]));
 delete rm;
}
